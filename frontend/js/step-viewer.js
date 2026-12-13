/**
 * SynthoCAD - Three.js STEP Viewer
 * Uses occt-import-js (OpenCASCADE WebAssembly) for STEP parsing
 * and Three.js for WebGL rendering with orbit controls.
 */

const stepViewer = (() => {
    // ── Internal State ───────────────────────────────────────────────────────
    let renderer = null;
    let scene = null;
    let camera = null;
    let controls = null;
    let animFrameId = null;
    let currentMeshes = [];
    let gridHelper = null;
    let gridBaseZ = 0;
    let _fitCenter = null;
    let _fitDistance = 300;
    let _fitUp = 120;
    let isWireframe = false;
    let occtReady = false;
    let occtInstance = null;

    const GRID_STEP = 5;
    let _viewHeight = 300;          // world units visible vertically at zoom 1 (orthographic)
    let _aspect = 1;

    // ── Multi-model / Move State ─────────────────────────────────────────────
    // Every model lives in   pivot (Group, at bbox centre)  →  inner (Group, offset by -centre)  →  face meshes.
    // Moving a model changes only pivot.position, so mesh geometry stays in the
    // original STEP coordinates (which the backend face analysis relies on).
    // The "base" model is the one the edit pipeline / face selection work on;
    // "extra" models are additional parts dropped into the scene.
    let _baseModel = null;          // { id, name, pivot, inner, meshes }
    let _extraModels = [];          // [{ id, name, pivot, inner, meshes }]
    let _modelSeq = 0;
    let transformControls = null;
    let _moveMode = false;
    let _selectedModel = null;      // model that owns what the move gizmo is attached to
    let _selectedComponent = null;  // the single part being moved (null = whole model)
    let _pointerDownOnGizmo = false;
    const EXTRA_COLORS = [0x9a8a5a, 0x6a9a7a, 0x9a6a8a, 0x7a7aaa, 0xa07a5a];

    // ── Face Selection State ─────────────────────────────────────────────────
    let raycaster = null;
    let selectedMesh = null;        // currently highlighted mesh (tooltip gold)
    let selectedOrigMat = null;     // its original material (or array)
    let _selMat = null;             // lazily created on first init() — gold tooltip
    let _groupSelMat = null;        // green persistent highlight for group selection
    let _pointerDownPos = null;     // track pointer position for click vs drag
    const CLICK_THRESHOLD = 4;      // max pixels to still count as a click

    // ── Group Selection State ────────────────────────────────────────────────
    // Map of faceId → { mesh, savedMat } for persistently highlighted group faces
    let _groupHighlightMeshes = new Map();
    // External callback fired whenever a face is clicked: fn(faceId)
    let _faceClickCb = null;
    let _faceSelectionEnabled = true;

    // ── Point Pick State ─────────────────────────────────────────────────────
    let _pointPickMode = false;
    let _pointPickCb = null;        // fn([x,y,z]) called when surface is clicked
    let _pendingPointMarker = null; // dot group for the just-clicked-not-yet-named point
    let _pendingMarkerFrame = null; // component group the pending point was picked on
    let _namedPointMarkers = new Map(); // name → THREE.Group (permanent dot + label)

    // ── OCP Feature Index ────────────────────────────────────────────────────
    // Populated via setFaceFeatures(); maps face-id → {surfType, label, details, block}
    let _faceIndex = {};            // { 'f0': { surfType, label, details, block } }

    const STATUS = {
        idle: 'Drop or generate a STEP file to view in 3D',
        loading: 'Loading STEP file…',
        occtLoading: 'Initialising geometry engine…',
        error: (msg) => `⚠ ${msg}`,
    };

    // ── Public API ────────────────────────────────────────────────────────────
    async function init() {
        if (renderer) return; // already initialised

        const canvas = document.getElementById('step3d-canvas');
        if (!canvas) return;

        // Renderer
        renderer = new THREE.WebGLRenderer({ canvas, antialias: true });
        renderer.setPixelRatio(window.devicePixelRatio);
        renderer.shadowMap.enabled = true;
        renderer.shadowMap.type = THREE.PCFSoftShadowMap;

        // Scene
        scene = new THREE.Scene();
        scene.background = new THREE.Color(0x1a1a1a);

        // Large grid + camera-follow gives an "infinite" ground-plane effect.
        gridHelper = new THREE.GridHelper(6000, 1200, 0x2a2a2a, 0x2a2a2a);
        gridHelper.rotation.x = Math.PI / 2;   // lie in the XY plane: STEP models are Z-up
        scene.add(gridHelper);

        // Lighting
        const ambient = new THREE.AmbientLight(0xffffff, 0.45);
        scene.add(ambient);

        const hemi = new THREE.HemisphereLight(0xffffff, 0x333344, 0.5);
        hemi.position.set(0, 0, 1);
        scene.add(hemi);

        const dirA = new THREE.DirectionalLight(0xffffff, 0.9);
        dirA.position.set(80, -60, 120);
        dirA.castShadow = true;
        scene.add(dirA);

        const dirB = new THREE.DirectionalLight(0xaabbff, 0.35);
        dirB.position.set(-60, 80, -40);
        scene.add(dirB);

        // Camera — orthographic (CAD-style): a part keeps the same on-screen size no
        // matter how near or far it is, so moving parts never looks like resizing them.
        // Zooming changes camera.zoom (handled by OrbitControls) instead of distance.
        camera = new THREE.OrthographicCamera(-1, 1, 1, -1, -50000, 50000);
        // Z is up, as in the STEP file and the edit engine ("top" is +Z, "front" is -Y).
        // Must be set before OrbitControls is created, which reads it once.
        camera.up.set(0, 0, 1);
        camera.position.set(200, -200, 150);
        _applyFrustum();

        // OrbitControls — loaded via CDN addons
        controls = new THREE.OrbitControls(camera, canvas);
        controls.enableDamping = true;
        controls.dampingFactor = 0.07;
        controls.minZoom = 0.01;
        controls.maxZoom = 1000;

        // Move gizmo (TransformControls — loaded via CDN addons)
        if (THREE.TransformControls) {
            transformControls = new THREE.TransformControls(camera, canvas);
            transformControls.setMode('translate');
            transformControls.setSize(0.9);
            transformControls.addEventListener('dragging-changed', (e) => {
                controls.enabled = !e.value;
                if (!e.value && _selectedModel) {
                    window.dispatchEvent(new CustomEvent('stepviewer:model-moved', {
                        detail: _selectionInfo(),
                    }));
                }
            });
            scene.add(transformControls);
        } else {
            console.warn('[step-viewer] TransformControls not loaded — move mode unavailable');
        }

        // Resize handling
        const container = document.getElementById('step3d-container');
        const ro = new ResizeObserver(() => _resize());
        ro.observe(container);
        _resize();

        // Raycaster for face picking
        raycaster = new THREE.Raycaster();
        // Gold — tooltip / single-face selection highlight
        _selMat = new THREE.MeshPhongMaterial({
            color: 0xf0a020,
            emissive: 0x402800,
            specular: 0xffffff,
            shininess: 80,
            side: THREE.FrontSide,
        });
        // Green — persistent group-selection highlight
        _groupSelMat = new THREE.MeshPhongMaterial({
            color: 0x34d399,
            emissive: 0x0d4a30,
            specular: 0xffffff,
            shininess: 60,
            side: THREE.FrontSide,
        });
        canvas.addEventListener('pointerdown', _onPointerDown);
        canvas.addEventListener('pointerup', _onPointerUp);

        // Start render loop
        _renderLoop();

        // Pre-warm the OCCT engine in background
        _loadOcct();
    }

    // Load (or replace) the BASE model. Extra models already in the scene are kept,
    // and the base model keeps any offset the user gave it with the move gizmo.
    async function loadStepFile(file) {
        if (!file) return;
        _setStatus(STATUS.loading);
        const offset = _clearMeshes();

        try {
            await _ensureOcct();
            const buffer = await file.arrayBuffer();
            await _importAndRender(new Uint8Array(buffer), file.name, offset);
        } catch (err) {
            console.error('[step-viewer] loadStepFile failed:', err);
            _setStatus(STATUS.error(err.message || 'Failed to load STEP file'));
        }
    }

    async function loadStepUrl(url) {
        if (!url) return;
        _setStatus(STATUS.loading);
        const offset = _clearMeshes();

        try {
            await _ensureOcct();
            const resp = await fetch(url);
            if (!resp.ok) throw new Error(`HTTP ${resp.status} fetching STEP`);
            const buffer = await resp.arrayBuffer();
            const name = url.split('/').pop() || 'model.step';
            await _importAndRender(new Uint8Array(buffer), name, offset);
        } catch (err) {
            console.error('[step-viewer] loadStepUrl failed:', err);
            _setStatus(STATUS.error(err.message || 'Failed to fetch STEP file'));
        }
    }

    // ── Extra models (added alongside the base model) ─────────────────────────

    /** Add an extra model from a URL next to the existing ones. Throws on failure. */
    async function addStepUrl(url, displayName) {
        if (!url) throw new Error('No STEP URL given');
        await _ensureOcct();
        const resp = await fetch(url);
        if (resp.status === 404) throw new Error('STEP file not found — the template may not be built yet');
        if (!resp.ok) throw new Error(`HTTP ${resp.status} fetching STEP`);
        const buffer = await resp.arrayBuffer();
        const name = displayName || url.split('/').pop() || 'model.step';
        return _addExtraModel(new Uint8Array(buffer), name);
    }

    /** Add an extra model from a local File next to the existing ones. Throws on failure. */
    async function addStepFile(file, displayName) {
        if (!file) throw new Error('No file given');
        await _ensureOcct();
        const buffer = await file.arrayBuffer();
        return _addExtraModel(new Uint8Array(buffer), displayName || file.name);
    }

    function _addExtraModel(uint8Array, name) {
        const result = _readStep(uint8Array);
        const id = `m${++_modelSeq}`;
        const tint = new THREE.Color(EXTRA_COLORS[(_modelSeq - 1) % EXTRA_COLORS.length]);
        const model = _buildModel(result, { id, name, isBase: false, defaultColor: tint });
        if (model.meshes.length === 0) throw new Error('STEP file contains no geometry');

        // Place it to the right of everything already in the scene, resting on the same
        // floor, with front faces lined up so a deep part never hides a small one
        // from the default (front-facing) camera.
        const existing = _sceneBounds();
        const size = _localBounds(model.meshes).getSize(new THREE.Vector3());
        if (!existing.isEmpty()) {
            const exSize = existing.getSize(new THREE.Vector3());
            const gap = Math.max(exSize.x, size.x, 1) * 0.15;
            model.pivot.position.set(
                existing.max.x + gap + size.x / 2,
                existing.min.y + size.y / 2,
                existing.min.z + size.z / 2
            );
        }

        model.home = model.pivot.position.clone();
        scene.add(model.pivot);
        _extraModels.push(model);
        isWireframe && _setWireframe(model.meshes, true);
        _setStatus('');
        if (gridHelper) gridHelper.visible = false;
        _fitCameraToMeshes();
        window.dispatchEvent(new CustomEvent('stepviewer:model-added', { detail: _modelInfo(model) }));
        return _modelInfo(model);
    }

    /** Remove the model attached to the move gizmo. Only extra models can be removed. */
    function removeSelectedModel() {
        if (!_selectedModel || _selectedModel === _baseModel) return false;
        const model = _selectedModel;
        _selectModel(null);
        _disposeModel(model);
        _extraModels = _extraModels.filter(m => m !== model);
        window.dispatchEvent(new CustomEvent('stepviewer:model-removed', { detail: { id: model.id, name: model.name } }));
        return true;
    }

    /** Remove every extra model, keeping the base model. */
    function clearExtraModels() {
        if (_selectedModel && _selectedModel !== _baseModel) _selectModel(null);
        _extraModels.forEach(_disposeModel);
        _extraModels = [];
    }

    function hasModel() {
        return !!_baseModel || _extraModels.length > 0;
    }

    function getModels() {
        return [_baseModel, ..._extraModels].filter(Boolean).map(_modelInfo);
    }

    // ── Move mode ─────────────────────────────────────────────────────────────

    /** In move mode, clicking a model attaches a drag gizmo to it instead of selecting faces. */
    function setMoveMode(active) {
        if (active && !transformControls) return false;
        _moveMode = !!active;
        if (_moveMode) {
            _deselectFace();
            _hideFaceTooltip();
            // Start with the most recently added model so a fresh drop is immediately movable.
            const m = _extraModels[_extraModels.length - 1] || _baseModel;
            _selectModel(m, m && m.components.length > 1 ? m.components[0] : null);
        } else {
            _selectModel(null);
        }
        return _moveMode;
    }

    function isMoveMode() {
        return _moveMode;
    }

    /**
     * Attach the move gizmo to a whole model, or to one component of it.
     * A model with a single solid is always moved as a whole.
     */
    function _selectModel(model, component = null) {
        _selectedModel = model || null;
        _selectedComponent = (model && component && model.components.length > 1) ? component : null;
        if (transformControls) {
            const target = _selectedComponent ? _selectedComponent.pivot
                : _selectedModel ? _selectedModel.pivot : null;
            if (target) transformControls.attach(target);
            else transformControls.detach();
        }
        window.dispatchEvent(new CustomEvent('stepviewer:model-selected', {
            detail: _selectionInfo(),
        }));
    }

    function _selectionInfo() {
        if (!_selectedModel) return null;
        const info = _modelInfo(_selectedModel);
        if (_selectedComponent) {
            const p = _selectedComponent.pivot.position;
            info.component = { id: _selectedComponent.id, name: _selectedComponent.name, position: [p.x, p.y, p.z] };
        }
        return info;
    }

    /** Put the selected part (or whole model) back where it was first placed. */
    function resetSelectedPosition() {
        if (_selectedComponent && _selectedComponent.home) {
            _selectedComponent.pivot.position.copy(_selectedComponent.home);
        } else if (_selectedModel && _selectedModel.home) {
            _selectedModel.pivot.position.copy(_selectedModel.home);
        } else {
            return false;
        }
        window.dispatchEvent(new CustomEvent('stepviewer:model-moved', { detail: _selectionInfo() }));
        return true;
    }

    function _modelInfo(model) {
        const p = model.pivot.position;
        return {
            id: model.id,
            name: model.name,
            isBase: model === _baseModel,
            position: [p.x, p.y, p.z],
            components: model.components.map(c => ({ id: c.id, name: c.name })),
        };
    }

    function _findModelById(id) {
        if (_baseModel && _baseModel.id === id) return _baseModel;
        return _extraModels.find(m => m.id === id) || null;
    }

    function _allModelMeshes() {
        const meshes = _baseModel ? [..._baseModel.meshes] : [];
        _extraModels.forEach(m => meshes.push(...m.meshes));
        return meshes;
    }

    /** World-space bounds of every model in the scene. */
    function _sceneBounds() {
        const box = new THREE.Box3();
        if (scene) scene.updateMatrixWorld(true);
        _allModelMeshes().forEach(m => box.expandByObject(m));
        return box;
    }

    /** Bounds of mesh geometry in its own (STEP) coordinates, ignoring any move offset. */
    function _localBounds(meshes) {
        const box = new THREE.Box3();
        meshes.forEach(m => {
            if (!m.geometry) return;
            m.geometry.computeBoundingBox();
            box.union(m.geometry.boundingBox);
        });
        return box;
    }

    /** Re-centre a model's pivot on its geometry while keeping it where it is on screen. */
    function _recentrePivot(model) {
        const box = _localBounds(model.meshes);
        if (box.isEmpty()) return;
        const c = box.getCenter(new THREE.Vector3());
        const offset = model.pivot.position.clone().add(model.inner.position); // current translation
        model.inner.position.set(-c.x, -c.y, -c.z);
        model.pivot.position.copy(offset).add(c);
    }

    function _disposeModel(model) {
        if (!model) return;
        model.pivot.traverse(child => {
            if (child.isMesh) {
                if (child.geometry) child.geometry.dispose();
                const mats = Array.isArray(child.material) ? child.material : [child.material];
                mats.forEach(mt => {
                    if (mt && mt !== _selMat && mt !== _groupSelMat) mt.dispose();
                });
            }
        });
        if (model.pivot.parent) model.pivot.parent.remove(model.pivot);
    }

    function _setWireframe(meshes, on) {
        meshes.forEach(m => {
            if (!m.material) return;
            if (Array.isArray(m.material)) m.material.forEach(mat => { mat.wireframe = on; });
            else m.material.wireframe = on;
        });
    }

    function resetView() {
        if (!scene || !hasModel()) return;
        _fitCameraToMeshes();
    }

    // Apply a visual-only uniform scale to the currently loaded STEP model.
    // Keeping every face around the same bounds center preserves its shape
    // and proportions while leaving selection metadata intact.
    function scaleCurrentModel(factor) {
        if (!Number.isFinite(factor) || factor <= 0 || currentMeshes.length === 0) return false;

        // Work in the model's own coordinates so a moved model scales in place.
        const bounds = _localBounds(currentMeshes);
        if (bounds.isEmpty()) return false;
        const center = bounds.getCenter(new THREE.Vector3());

        currentMeshes.forEach(mesh => {
            const positions = mesh.geometry?.getAttribute('position');
            if (!positions) return;
            for (let i = 0; i < positions.count; i++) {
                positions.setXYZ(
                    i,
                    center.x + (positions.getX(i) - center.x) * factor,
                    center.y + (positions.getY(i) - center.y) * factor,
                    center.z + (positions.getZ(i) - center.z) * factor
                );
            }
            positions.needsUpdate = true;
            mesh.geometry.computeBoundingBox();
            mesh.geometry.computeBoundingSphere();
        });

        _fitCameraToMeshes();
        return true;
    }

    function toggleWireframe() {
        isWireframe = !isWireframe;
        _setWireframe(_allModelMeshes(), isWireframe);
        // Keep the selection highlight material in sync
        if (_selMat) _selMat.wireframe = isWireframe;
        // Keep stored original material in sync so deselect doesn't revert wireframe state
        if (selectedOrigMat) {
            if (Array.isArray(selectedOrigMat)) {
                selectedOrigMat.forEach(mat => { mat.wireframe = isWireframe; });
            } else {
                selectedOrigMat.wireframe = isWireframe;
            }
        }
        const btn = document.getElementById('step3d-btn-wire');
        if (btn) btn.classList.toggle('active', isWireframe);
    }

    function dispose() {
        if (animFrameId) cancelAnimationFrame(animFrameId);
        _clearMeshes();
        clearExtraModels();
        if (transformControls) {
            transformControls.detach();
            transformControls.dispose();
            transformControls = null;
        }
        if (renderer) {
            const canvas = renderer.domElement;
            canvas.removeEventListener('pointerdown', _onPointerDown);
            canvas.removeEventListener('pointerup', _onPointerUp);
            renderer.dispose();
            renderer = null;
        }
        scene = null; camera = null; controls = null;
        _hideFaceTooltip();
    }

    // ── Private Helpers ───────────────────────────────────────────────────────

    function _renderLoop() {
        animFrameId = requestAnimationFrame(_renderLoop);
        if (controls) controls.update();
        _updateInfiniteGrid();
        if (renderer && scene && camera) renderer.render(scene, camera);
    }

    function _updateInfiniteGrid() {
        if (!gridHelper || !controls) return;

        // Anchor to orbit target (model focus) so zooming does not make the model look like it is floating.
        const anchor = controls.target;
        gridHelper.position.x = Math.round(anchor.x / GRID_STEP) * GRID_STEP;
        gridHelper.position.y = Math.round(anchor.y / GRID_STEP) * GRID_STEP;
        gridHelper.position.z = gridBaseZ;
    }

    function _resize() {
        const container = document.getElementById('step3d-container');
        if (!container || !renderer || !camera) return;
        const w = container.clientWidth;
        const h = container.clientHeight;
        renderer.setSize(w, h);
        _aspect = h > 0 ? w / h : 1;
        _applyFrustum();
    }

    /** Size the orthographic frustum to show _viewHeight world units vertically (at zoom 1). */
    function _applyFrustum() {
        if (!camera) return;
        const halfH = _viewHeight / 2;
        const halfW = halfH * _aspect;
        camera.left = -halfW;
        camera.right = halfW;
        camera.top = halfH;
        camera.bottom = -halfH;
        camera.updateProjectionMatrix();
    }

    /**
     * Remove the BASE model (extra models stay). Returns the translation the user
     * had applied to it with the move gizmo, so a reload can keep it in place.
     */
    function _clearMeshes() {
        clearAllGroupHighlights();
        clearAllPointMarkers();
        _deselectFace();    // restore material before disposing
        let offset = null;
        if (_baseModel) {
            offset = _baseModel.pivot.position.clone().add(_baseModel.inner.position);
            if (_selectedModel === _baseModel) _selectModel(null);
            _disposeModel(_baseModel);
            _baseModel = null;
        }
        currentMeshes = [];
        _hideFaceTooltip();

        if (_extraModels.length === 0) {
            isWireframe = false;
            const btn = document.getElementById('step3d-btn-wire');
            if (btn) btn.classList.remove('active');
            // Empty scene: show grid as a visual guide before any model is loaded.
            if (gridHelper) gridHelper.visible = true;
        }
        window.dispatchEvent(new CustomEvent('stepviewer:model-cleared'));
        return offset;
    }

    function _setStatus(msg) {
        const el = document.getElementById('step3d-status');
        if (!el) return;
        el.textContent = msg;
        el.style.display = msg ? 'flex' : 'none';
    }

    async function _loadOcct() {
        if (occtReady || occtInstance) return;
        try {
            _setStatus(STATUS.occtLoading);
            // occt-import-js >= 0.0.14 exposes `occtimportjs` as the global initialiser.
            // The CDN build resolves the .wasm file automatically from the same URL.
            occtInstance = await occtimportjs();
            occtReady = true;
            _setStatus(STATUS.idle);
        } catch (err) {
            console.error('[step-viewer] OCCT init failed:', err);
            _setStatus(STATUS.error('Geometry engine failed to load – check network'));
        }
    }

    async function _ensureOcct() {
        if (occtReady && occtInstance) return;
        await _loadOcct();
        // Wait until ready (with a timeout)
        let waited = 0;
        while (!occtReady && waited < 30000) {
            await _sleep(200);
            waited += 200;
        }
        if (!occtReady) throw new Error('Geometry engine timed out');
    }

    function _readStep(uint8Array) {
        // v0.0.14+: ReadStepFile accepts a Uint8Array directly — no virtual FS needed.
        const result = occtInstance.ReadStepFile(uint8Array, {
            linearDeflection: 0.1,
            angularDeflection: 0.5,
        });
        if (!result || !result.success) {
            throw new Error('OCCT could not parse the STEP file');
        }
        return result;
    }

    /**
     * Build a model (pivot → inner → one mesh per B-rep face) from an OCCT result.
     * Face ids (f0, f1, …) follow step_analyzer.py's face enumeration order.
     */
    function _buildModel(result, { id, name, isBase, defaultColor }) {
        const pivot = new THREE.Group();
        const inner = new THREE.Group();
        pivot.add(inner);
        pivot.userData = { modelId: id, modelName: name, isModel: true };
        const meshes = [];
        const fallbackColor = defaultColor || new THREE.Color(0x7090b0);
        let globalFaceIdx = 0;

        const toColor = (arr) => arr ? new THREE.Color(arr[0] / 255, arr[1] / 255, arr[2] / 255) : null;

        // One component (sub-group) per solid in the STEP file, so each part of an
        // assembly can be moved on its own:  inner → compPivot → compInner → meshes.
        const components = [];
        let comp = null;

        const addMesh = (geom, color, meshName, faceId) => {
            const mat = new THREE.MeshPhongMaterial({
                color,
                specular: 0x666666,
                shininess: 60,
                side: THREE.FrontSide,
            });
            const mesh = new THREE.Mesh(geom, mat);
            mesh.castShadow = true;
            mesh.receiveShadow = true;
            mesh.userData = {
                // Only base-model faces carry a featureId: face selection, group
                // selection and the edit pipeline all refer to the base model.
                featureId: isBase ? faceId : undefined,
                faceId,
                modelId: id,
                componentId: comp.id,
                meshName,
                origColor: color.clone(),
            };
            comp.inner.add(mesh);
            comp.meshes.push(mesh);
            meshes.push(mesh);
        };

        result.meshes.forEach((occtMesh, solidIdx) => {
            comp = {
                id: `${id}:c${solidIdx}`,
                name: occtMesh.name || `Part ${solidIdx + 1}`,
                pivot: new THREE.Group(),
                inner: new THREE.Group(),
                meshes: [],
            };
            comp.pivot.add(comp.inner);
            inner.add(comp.pivot);
            components.push(comp);

            const srcPos = occtMesh.attributes.position
                ? new Float32Array(occtMesh.attributes.position.array) : null;
            const srcNorm = occtMesh.attributes.normal
                ? new Float32Array(occtMesh.attributes.normal.array) : null;
            const srcIdx = occtMesh.index
                ? new Uint32Array(occtMesh.index.array) : null;
            const solidName = occtMesh.name || '';
            const solidColor = toColor(occtMesh.color);

            const brepFaces = occtMesh.brep_faces && occtMesh.brep_faces.length > 0
                ? occtMesh.brep_faces
                : null;

            if (!brepFaces) {
                // ── Fallback: no face table — add as one solid mesh ──────────
                if (srcPos) {
                    const geom = new THREE.BufferGeometry();
                    geom.setAttribute('position', new THREE.BufferAttribute(srcPos, 3));
                    if (srcNorm) geom.setAttribute('normal', new THREE.BufferAttribute(srcNorm, 3));
                    if (srcIdx) geom.setIndex(new THREE.BufferAttribute(srcIdx, 1));
                    if (!srcNorm) geom.computeVertexNormals();
                    addMesh(geom, solidColor || fallbackColor.clone(), solidName, `f${globalFaceIdx}`);
                }
                globalFaceIdx++;
                return;
            }

            // ── One Three.js mesh per brep_face ──────────────────────────────
            brepFaces.forEach((brepFace) => {
                const first = brepFace.first;   // inclusive triangle index
                const last = brepFace.last;     // inclusive triangle index

                // Collect triangle vertex indices for this face only
                const rawIdxBuf = [];
                if (srcIdx) {
                    for (let t = first; t <= last; t++) {
                        rawIdxBuf.push(srcIdx[t * 3], srcIdx[t * 3 + 1], srcIdx[t * 3 + 2]);
                    }
                } else if (srcPos) {
                    // Non-indexed: vertices are already sequential triplets
                    for (let t = first; t <= last; t++) {
                        rawIdxBuf.push(t * 3, t * 3 + 1, t * 3 + 2);
                    }
                }

                if (rawIdxBuf.length === 0) { globalFaceIdx++; return; }

                // Remap to a compact local vertex set
                const uniqueVerts = Array.from(new Set(rawIdxBuf)).sort((a, b) => a - b);
                const remap = new Map(uniqueVerts.map((v, i) => [v, i]));
                const vCount = uniqueVerts.length;

                const pos = new Float32Array(vCount * 3);
                const norm = srcNorm ? new Float32Array(vCount * 3) : null;

                for (let i = 0; i < vCount; i++) {
                    const v = uniqueVerts[i];
                    pos[i * 3] = srcPos[v * 3];
                    pos[i * 3 + 1] = srcPos[v * 3 + 1];
                    pos[i * 3 + 2] = srcPos[v * 3 + 2];
                    if (norm) {
                        norm[i * 3] = srcNorm[v * 3];
                        norm[i * 3 + 1] = srcNorm[v * 3 + 1];
                        norm[i * 3 + 2] = srcNorm[v * 3 + 2];
                    }
                }

                const localIdx = new Uint32Array(rawIdxBuf.map(v => remap.get(v)));

                const geom = new THREE.BufferGeometry();
                geom.setAttribute('position', new THREE.BufferAttribute(pos, 3));
                if (norm) geom.setAttribute('normal', new THREE.BufferAttribute(norm, 3));
                geom.setIndex(new THREE.BufferAttribute(localIdx, 1));
                if (!norm) geom.computeVertexNormals();

                // Colour priority: per-face → solid → default
                const color = toColor(brepFace.color) || (solidColor ? solidColor.clone() : fallbackColor.clone());
                addMesh(geom, color, solidName, `f${globalFaceIdx}`);
                globalFaceIdx++;
            });
        });

        // Centre each component's pivot on its own geometry so the gizmo sits on the part.
        components.forEach(c => {
            const box = _localBounds(c.meshes);
            if (box.isEmpty()) return;
            const cc = box.getCenter(new THREE.Vector3());
            c.inner.position.set(-cc.x, -cc.y, -cc.z);
            c.pivot.position.copy(cc);
            c.home = cc.clone();
        });
        const model = { id, name, pivot, inner, meshes, components: components.filter(c => c.meshes.length) };
        // Put the pivot at the geometry centre so the move gizmo sits on the model.
        _recentrePivot(model);
        return model;
    }

    async function _importAndRender(uint8Array, filename, keepOffset) {
        const result = _readStep(uint8Array);
        const model = _buildModel(result, { id: 'base', name: filename, isBase: true });
        model.home = model.pivot.position.clone();   // its original STEP position

        if (keepOffset) {
            // Re-apply the translation the previous base model had been moved by.
            model.pivot.position.add(keepOffset);
        }

        scene.add(model.pivot);
        _baseModel = model;
        currentMeshes = model.meshes;
        if (isWireframe) _setWireframe(currentMeshes, true);

        _setStatus('');   // hide status overlay

        // Fit camera so the model fills the view nicely
        _fitCameraToMeshes();

        // Model loaded: keep viewer void by hiding the construction grid.
        if (gridHelper) gridHelper.visible = false;
        if (_moveMode && !_selectedModel) _selectModel(_baseModel);
        window.dispatchEvent(new CustomEvent('stepviewer:model-loaded', {
            detail: {
                filename,
                faceCount: currentMeshes.length,
            }
        }));
    }

    function _fitCameraToMeshes() {
        if (!hasModel() || !camera || !controls) return;

        const box = _sceneBounds();   // all models, including moved / extra ones

        if (box.isEmpty()) return;

        const center = new THREE.Vector3();
        const size = new THREE.Vector3();
        box.getCenter(center);
        box.getSize(size);

        // Place the infinite grid just below the model to avoid visual overlap.
        gridBaseZ = box.min.z - 0.1;

        const maxDim = Math.max(size.x, size.y, size.z, 1e-3);
        // Same framing the old 45° perspective view gave: ~1.8× the largest dimension.
        _viewHeight = maxDim * 1.8;
        const camDist = maxDim * 2.2;
        _fitDistance = camDist;
        _fitUp = camDist * 0.4;
        _fitCenter = center.clone();

        camera.position.copy(center);
        camera.position.y -= camDist;
        camera.position.z += camDist * 0.4;
        camera.position.x += camDist * 0.3;
        // Generous clip range (negative near is valid for orthographic) so a part
        // dragged toward the viewer is never cut off.
        camera.near = -camDist * 50;
        camera.far = camDist * 50;
        camera.zoom = 1;
        _applyFrustum();

        controls.target.copy(center);
        controls.update();
    }

    function setPresetView(viewName) {
        if (!camera || !controls || !hasModel()) return;

        const center = _fitCenter ? _fitCenter.clone() : controls.target.clone();
        const d = Math.max(_fitDistance, 1);
        const up = Math.max(_fitUp, d * 0.25);

        switch ((viewName || '').toLowerCase()) {
            case 'top':
                camera.position.set(center.x, center.y, center.z + d);
                break;
            case 'bottom':
                camera.position.set(center.x, center.y, center.z - d);
                break;
            case 'front':
                camera.position.set(center.x, center.y - d, center.z + up);
                break;
            case 'back':
                camera.position.set(center.x, center.y + d, center.z + up);
                break;
            case 'left':
                camera.position.set(center.x - d, center.y, center.z + up);
                break;
            case 'right':
                camera.position.set(center.x + d, center.y, center.z + up);
                break;
            case 'isometric':
            default:
                camera.position.set(center.x + d * 0.85, center.y - d * 0.85, center.z + d * 0.7);
                break;
        }

        controls.target.copy(center);
        controls.update();
    }

    function _sleep(ms) {
        return new Promise(resolve => setTimeout(resolve, ms));
    }

    // ── Face picking ──────────────────────────────────────────────────────────

    function _onPointerDown(event) {
        _pointerDownPos = { x: event.clientX, y: event.clientY };
        // A press on a gizmo handle is a move, never a pick.
        _pointerDownOnGizmo = !!(transformControls && _moveMode &&
            (transformControls.dragging || transformControls.axis));
    }

    function _onPointerUp(event) {
        if (!_pointerDownPos) return;
        const dx = event.clientX - _pointerDownPos.x;
        const dy = event.clientY - _pointerDownPos.y;
        const dist = Math.sqrt(dx * dx + dy * dy);
        _pointerDownPos = null;

        if (_pointerDownOnGizmo) { _pointerDownOnGizmo = false; return; }

        // Only treat as a "click" if the pointer barely moved (not an orbit drag)
        if (dist > CLICK_THRESHOLD) return;

        _doFacePick(event);
    }

    function _doFacePick(event) {
        if (!renderer || !camera || !hasModel()) return;

        const canvas = renderer.domElement;
        const rect = canvas.getBoundingClientRect();
        const mouse = new THREE.Vector2(
            ((event.clientX - rect.left) / rect.width) * 2 - 1,
            ((event.clientY - rect.top) / rect.height) * -2 + 1
        );

        raycaster.setFromCamera(mouse, camera);

        // ── Move mode: click picks which model the gizmo is attached to ───────
        if (_moveMode) {
            const modelHits = raycaster.intersectObjects(_allModelMeshes(), false);
            if (modelHits.length === 0) { _selectModel(null); return; }
            const hitMesh = modelHits[0].object;
            const model = _findModelById(hitMesh.userData.modelId);
            if (!model) return;
            // Click = move just this part; Shift+click = move the whole model.
            const component = event.shiftKey ? null
                : model.components.find(c => c.id === hitMesh.userData.componentId) || null;
            _selectModel(model, component);
            return;
        }

        if (currentMeshes.length === 0) return;
        const hits = raycaster.intersectObjects(currentMeshes, false);

        // ── Point-pick mode: capture surface intersection coords ──────────────
        if (_pointPickMode) {
            if (hits.length === 0) return;
            // Report the point in the base model's own (STEP) coordinates so it
            // stays correct for the backend even after the model has been moved.
            // mesh.parent is the component's inner group, whose frame is the STEP frame.
            const frame = hits[0].object.parent || _baseModel.inner;
            const pt = frame.worldToLocal(hits[0].point.clone());
            _removePendingMarker();
            _pendingPointMarker = _makePointMarkerGroup([pt.x, pt.y, pt.z], null);
            frame.add(_pendingPointMarker);
            _pendingMarkerFrame = frame;
            if (_pointPickCb) _pointPickCb([
                parseFloat(pt.x.toFixed(4)),
                parseFloat(pt.y.toFixed(4)),
                parseFloat(pt.z.toFixed(4)),
            ]);
            return;  // do not perform face selection
        }

        if (!_faceSelectionEnabled) {
            _deselectFace();
            _hideFaceTooltip();
            return;
        }

        if (hits.length === 0) {
            _deselectFace();
            _hideFaceTooltip();
            return;
        }

        const hit = hits[0];
        const mesh = hit.object;
        const fid = mesh.userData.featureId || null;

        if (mesh === selectedMesh) {
            // Second click on the same face — toggle off tooltip selection
            _deselectFace();
            _hideFaceTooltip();
            // Still fire the group callback so app.js can toggle it in/out
            if (_faceClickCb && fid) _faceClickCb(fid);
            return;
        }

        _deselectFace();

        selectedMesh = mesh;
        // If this face is group-highlighted, save the green mat as "original"
        // so deselecting tooltip restores the green highlight correctly.
        selectedOrigMat = mesh.material;
        mesh.material = _selMat;

        _showFaceTooltip(event.clientX, event.clientY, mesh);

        // Notify app.js — used by group-selection mode
        if (_faceClickCb && fid) _faceClickCb(fid);
    }

    // ── Group highlight helpers ───────────────────────────────────────────────

    /** Find a loaded mesh by its feature id string (e.g. 'f3'). */
    function _findMeshByFaceId(faceId) {
        return currentMeshes.find(m => m.userData.featureId === faceId) || null;
    }

    /**
     * Apply or remove the persistent green group-selection highlight on a face mesh.
     * @param {string} faceId   e.g. 'f3'
     * @param {boolean} isSelected
     */
    function setGroupFaceSelected(faceId, isSelected) {
        const mesh = _findMeshByFaceId(faceId);
        if (!mesh) return;

        if (isSelected) {
            if (_groupHighlightMeshes.has(faceId)) return; // already highlighted
            // Save the true base material. If this face is currently tooltip-selected,
            // mesh.material is the temporary gold _selMat, while selectedOrigMat holds
            // the real material we need to restore later.
            const savedMat = (selectedMesh === mesh && selectedOrigMat) ? selectedOrigMat : mesh.material;
            _groupHighlightMeshes.set(faceId, { mesh, savedMat });
            mesh.material = _groupSelMat;
            // If this mesh is also the tooltip-selected one, update its saved origMat
            // so deselecting tooltip won't accidentally restore the pre-group material.
            if (selectedMesh === mesh) selectedOrigMat = _groupSelMat;
        } else {
            const entry = _groupHighlightMeshes.get(faceId);
            if (!entry) return;
            // Restore saved material only when the mesh is NOT currently lit by the tooltip
            if (selectedMesh !== mesh) {
                mesh.material = entry.savedMat;
            } else {
                // Tooltip is active — update savedOrigMat so deselect restores plain material
                selectedOrigMat = entry.savedMat;
            }
            _groupHighlightMeshes.delete(faceId);
        }
    }

    /** Remove all persistent group highlights (e.g. when group-mode is turned off). */
    function clearAllGroupHighlights() {
        _groupHighlightMeshes.forEach(({ mesh, savedMat }, faceId) => {
            if (selectedMesh !== mesh) {
                mesh.material = savedMat;
            } else {
                selectedOrigMat = savedMat;
            }
        });
        _groupHighlightMeshes.clear();
    }

    /**
     * Register a callback invoked whenever a face mesh is clicked in the 3D viewer.
     * The callback receives the face-id string (e.g. 'f3').
     * @param {function|null} fn
     */
    function setFaceClickCallback(fn) {
        _faceClickCb = fn;
    }

    function setFaceSelectionEnabled(enabled) {
        _faceSelectionEnabled = !!enabled;
        if (!_faceSelectionEnabled) {
            _deselectFace();
            _hideFaceTooltip();
        }
    }

    // ── Point pick public API ─────────────────────────────────────────────────

    /** Enable / disable point-pick mode. While active, clicks capture surface coords. */
    function enablePointPick(active) {
        _pointPickMode = active;
        if (!active) _removePendingMarker();
    }

    /** Register a callback fn([x,y,z]) called every time the user clicks on the model surface. */
    function setPointPickCallback(fn) {
        _pointPickCb = fn;
    }

    /** Place a permanent dot + label marker at xyz. */
    function addNamedPointMarker(name, xyz) {
        removeNamedPointMarker(name);   // replace if already exists
        if (!_baseModel) return;
        const group = _makePointMarkerGroup(xyz, name);
        // Attach to the part that was clicked so the marker moves with it.
        const frame = (_pendingMarkerFrame && _pendingMarkerFrame.parent) ? _pendingMarkerFrame
            : (_baseModel.components[0] ? _baseModel.components[0].inner : _baseModel.inner);
        frame.add(group);
        _namedPointMarkers.set(name, group);
    }

    /** Remove a named dot marker from the scene. */
    function removeNamedPointMarker(name) {
        const g = _namedPointMarkers.get(name);
        if (!g) return;
        if (g.parent) g.parent.remove(g);
        _disposeMarkerGroup(g);
        _namedPointMarkers.delete(name);
    }

    /** Remove all point markers (named + pending). */
    function clearAllPointMarkers() {
        _namedPointMarkers.forEach(g => {
            if (g.parent) g.parent.remove(g);
            _disposeMarkerGroup(g);
        });
        _namedPointMarkers.clear();
        _removePendingMarker();
    }

    function _deselectFace() {
        if (!selectedMesh) return;
        selectedMesh.material = selectedOrigMat;
        selectedMesh = null;
        selectedOrigMat = null;
    }

    function clearActiveFaceSelection() {
        _deselectFace();
        _hideFaceTooltip();
    }

    // ── Point marker helpers ──────────────────────────────────────────────────

    /**
     * Create a THREE.Group containing:
     *  - a screen-space dot (THREE.Points, fixed pixel size)
     *  - if name is given, a canvas-text Sprite label beside the dot
     */
    function _makePointMarkerGroup(xyz, name) {
        const group = new THREE.Group();
        group.userData.isPointMarker = true;

        // Screen-space dot — always 8 px wide regardless of zoom
        const geom = new THREE.BufferGeometry();
        geom.setAttribute('position', new THREE.Float32BufferAttribute([0, 0, 0], 3));
        const dotMat = new THREE.PointsMaterial({
            color: name ? 0x22d3ee : 0x67e8f9,  // solid cyan / lighter pending
            size: name ? 8 : 6,
            sizeAttenuation: false,
            depthTest: false,
        });
        const dot = new THREE.Points(geom, dotMat);
        group.add(dot);

        // Label sprite (named points only)
        if (name) {
            const sprite = _makeTextSprite(name);
            // Offset the label slightly up+right; scale relative to model size
            let off = 4;
            if (currentMeshes.length > 0) {
                const box = new THREE.Box3();
                currentMeshes.forEach(m => box.expandByObject(m));
                const sz = new THREE.Vector3();
                box.getSize(sz);
                off = Math.max(2, Math.min(20, sz.length() * 0.03));
            }
            sprite.position.set(off, off * 0.6, 0);
            group.add(sprite);
        }

        group.position.set(xyz[0], xyz[1], xyz[2]);
        return group;
    }

    /** Render a name string onto a canvas and return a THREE.Sprite. */
    function _makeTextSprite(text) {
        const cw = 128, ch = 28;
        const canvas = document.createElement('canvas');
        canvas.width = cw; canvas.height = ch;
        const ctx = canvas.getContext('2d');
        ctx.clearRect(0, 0, cw, ch);
        ctx.font = 'bold 13px monospace';
        ctx.fillStyle = '#22d3ee';
        ctx.fillText(text, 3, 19);
        const tex = new THREE.CanvasTexture(canvas);
        const mat = new THREE.SpriteMaterial({ map: tex, transparent: true, depthTest: false });
        const sprite = new THREE.Sprite(mat);
        // aspect-correct: cw/ch gives natural width, scale by a small world factor
        sprite.scale.set((cw / ch) * 6, 6, 1);
        return sprite;
    }

    /** Dispose all Three.js objects inside a marker group. */
    function _disposeMarkerGroup(group) {
        group.traverse(child => {
            if (child.geometry) child.geometry.dispose();
            if (child.material) {
                if (child.material.map) child.material.map.dispose();
                child.material.dispose();
            }
        });
    }

    function _removePendingMarker() {
        if (_pendingPointMarker) {
            if (_pendingPointMarker.parent) _pendingPointMarker.parent.remove(_pendingPointMarker);
            _disposeMarkerGroup(_pendingPointMarker);
            _pendingPointMarker = null;
        }
        _pendingMarkerFrame = null;
    }

    function _showFaceTooltip(clientX, clientY, mesh) {
        let tip = document.getElementById('step3d-face-tip');
        if (!tip) return;

        const fid = mesh.userData.featureId || '?';
        const info = _faceIndex[fid];  // may be undefined if features not yet loaded

        // Compute bounding-box dimensions of this face's geometry
        let dimStr = '';
        try {
            mesh.geometry.computeBoundingBox();
            const bb = mesh.geometry.boundingBox;
            const sz = new THREE.Vector3();
            bb.getSize(sz);
            const fmt = v => v.toFixed(2);
            dimStr = `${fmt(sz.x)} × ${fmt(sz.y)} × ${fmt(sz.z)} mm`;
        } catch (_) { /* geometry not ready */ }

        // ── Build tooltip HTML ────────────────────────────────────────────
        let html = `<div class="face-tip-row face-tip-header">
            <span class="face-tip-id">${fid.toUpperCase()}</span>`;

        if (info) {
            // Surface type badge
            const typeColor = {
                'Cylinder': '#4ade80', 'Plane': '#60a5fa',
                'Cone': '#f97316',     'Torus': '#c084fc', 'Sphere': '#facc15'
            }[info.surfType] || '#9ca3af';
            html += `<span class="face-tip-badge" style="background:${typeColor}22;color:${typeColor};border-color:${typeColor}55">${info.surfType}</span>`;
        }
        html += `</div>`;

        if (info) {
            // Primary dimension label (e.g. "Ø12.00 mm" or "horizontal")
            if (info.label) {
                html += `<div class="face-tip-row face-tip-label">${info.label}</div>`;
            }
            // Detail lines
            info.details.forEach(d => {
                html += `<div class="face-tip-row face-tip-detail">${d}</div>`;
            });
            // Block / shape pattern
            if (info.block) {
                const shapeLabel = info.block.shape.replace(/_/g, ' ').replace(/\b\w/g, c => c.toUpperCase());
                html += `<div class="face-tip-row face-tip-block">
                    <span class="face-tip-block-icon">⬡</span>
                    <span><strong>${shapeLabel}</strong> <span class="face-tip-conf">(${info.block.confidence}%)</span></span>
                </div>`;
                if (info.block.summary && info.block.summary !== info.block.shape) {
                    html += `<div class="face-tip-row face-tip-summary">${info.block.summary}</div>`;
                }
            }
        } else {
            // Fallback: show raw bbox
            if (dimStr) html += `<div class="face-tip-row face-tip-detail">${dimStr}</div>`;
            html += `<div class="face-tip-row face-tip-detail" style="opacity:0.5">Analyzing…</div>`;
        }

        tip.innerHTML = html;
        tip.style.display = 'block';

        // Position just above the cursor, inside the container
        const container = document.getElementById('step3d-container');
        const cRect = container.getBoundingClientRect();
        let tx = clientX - cRect.left + 14;
        let ty = clientY - cRect.top - 10;

        // Keep within bounds (rough)
        const TW = 270, TH = 120;
        if (tx + TW > cRect.width) tx = clientX - cRect.left - TW - 10;
        if (ty + TH > cRect.height) ty = clientY - cRect.top - TH - 6;
        if (ty < 4) ty = 4;

        tip.style.left = `${tx}px`;
        tip.style.top = `${ty}px`;
    }

    function _hideFaceTooltip() {
        const tip = document.getElementById('step3d-face-tip');
        if (tip) tip.style.display = 'none';
    }

    // ── Feature index builder ─────────────────────────────────────────────────
    /**
     * Ingest OCP feature data from the backend and build a fast face-id → info map.
     * Call this after getOcpParameters() returns.
     * @param {Object} features  The `features` object from /parameters/ocp/<file>
     */
    function setFaceFeatures(features) {
        _faceIndex = {};
        if (!features) return;

        // Build block lookup: face-id → block summary + shape_type
        const faceToBlock = {};
        (features.blocks || []).forEach(block => {
            const shape = block.shape_type || 'unknown';
            const conf  = block.confidence != null ? (block.confidence * 100).toFixed(0) : '?';
            const summary = block.summary || shape;
            (block.face_ids || []).forEach(fid => {
                faceToBlock[fid] = { shape, confidence: conf, summary };
            });
        });

        const holeIds = new Set((features.holes || []).map(h => h.id));

        function isBlockCompatible(surfType, block) {
            if (!block) return false;
            const shape = (block.shape || '').toLowerCase();
            const conf = parseFloat(block.confidence);
            if (Number.isFinite(conf) && conf < 60) return false;

            if (surfType === 'Plane') {
                return ['box', 'filleted_box', 'l_bracket', 'hex_prism', 'generic_solid'].includes(shape);
            }
            if (surfType === 'Cylinder' || surfType === 'Hole') {
                return shape.includes('cylinder') || ['tube', 'disc', 'flange', 'threaded_rod', 'splined_shaft', 'pipe_bend'].includes(shape);
            }
            if (surfType === 'Cone') {
                return shape === 'cone' || shape.includes('cylinder');
            }
            if (surfType === 'Sphere') {
                return shape === 'sphere';
            }
            if (surfType === 'Torus') {
                return shape === 'torus' || shape === 'pipe_bend';
            }
            return false;
        }

        // Cylinders
        (features.cylinders || []).forEach(c => {
            const surfType = holeIds.has(c.id) ? 'Hole' : 'Cylinder';
            const blkRaw = faceToBlock[c.id];
            const blk = isBlockCompatible(surfType, blkRaw) ? blkRaw : null;
            _faceIndex[c.id] = {
                surfType,
                label: `${surfType === 'Hole' ? 'Hole ' : ''}Ø${(c.radius_mm * 2).toFixed(2)} mm`,
                details: [
                    `Radius: ${c.radius_mm} mm`,
                    `Axis: [${c.axis.map(v => v.toFixed(2)).join(', ')}]`,
                    `Location: [${c.location.map(v => v.toFixed(2)).join(', ')}]`,
                ],
                block: blk || null,
            };
        });

        // Planes
        (features.planes || []).forEach(p => {
            const blkRaw = faceToBlock[p.id];
            const blk = isBlockCompatible('Plane', blkRaw) ? blkRaw : null;
            const dim = p.dims ? `${p.dims[0].toFixed(1)} × ${p.dims[1].toFixed(1)} mm` : '';
            _faceIndex[p.id] = {
                surfType: 'Plane',
                label: (p.face_type || 'plane').replace(/_/g, ' '),
                details: [
                    dim ? `Dims: ${dim}` : '',
                    `Normal: [${p.normal.map(v => v.toFixed(2)).join(', ')}]`,
                    `Location: [${p.location.map(v => v.toFixed(2)).join(', ')}]`,
                ].filter(Boolean),
                block: blk || null,
            };
        });

        // Cones
        (features.cones || []).forEach(c => {
            const blkRaw = faceToBlock[c.id];
            const blk = isBlockCompatible('Cone', blkRaw) ? blkRaw : null;
            _faceIndex[c.id] = {
                surfType: 'Cone',
                label: `r=${c.apex_radius_mm} mm, α=${c.half_angle_deg.toFixed(1)}°`,
                details: [
                    `Ref radius: ${c.apex_radius_mm} mm`,
                    `Half-angle: ${c.half_angle_deg.toFixed(1)}°`,
                ],
                block: blk || null,
            };
        });

        // Spheres
        (features.spheres || []).forEach(s => {
            const blkRaw = faceToBlock[s.id];
            const blk = isBlockCompatible('Sphere', blkRaw) ? blkRaw : null;
            _faceIndex[s.id] = {
                surfType: 'Sphere',
                label: `Ø${(s.diameter_mm ?? (s.radius_mm * 2)).toFixed(2)} mm`,
                details: [
                    `Radius: ${s.radius_mm} mm`,
                    `Location: [${s.location.map(v => v.toFixed(2)).join(', ')}]`,
                ],
                block: blk || null,
            };
        });

        // Tori
        (features.tori || []).forEach(t => {
            const blkRaw = faceToBlock[t.id];
            const blk = isBlockCompatible('Torus', blkRaw) ? blkRaw : null;
            _faceIndex[t.id] = {
                surfType: 'Torus',
                label: `R=${t.major_radius_mm} r=${t.minor_radius_mm} mm`,
                details: [
                    `Major R: ${t.major_radius_mm} mm`,
                    `Minor r: ${t.minor_radius_mm} mm`,
                ],
                block: blk || null,
            };
        });

        console.log(`[step-viewer] Face index built: ${Object.keys(_faceIndex).length} entries`);
    }

    // ── Public surface ────────────────────────────────────────────────────────
    return {
        init, loadStepFile, loadStepUrl, resetView, scaleCurrentModel, toggleWireframe, dispose, setFaceFeatures,
        setPresetView,
        // Multi-model + move
        addStepUrl, addStepFile, removeSelectedModel, clearExtraModels, hasModel, getModels,
        setMoveMode, isMoveMode, resetSelectedPosition,
        // Group-selection integration
        setFaceClickCallback, setFaceSelectionEnabled, setGroupFaceSelected, clearAllGroupHighlights, clearActiveFaceSelection,
        // Point-pick integration
        enablePointPick, setPointPickCallback,
        addNamedPointMarker, removeNamedPointMarker, clearAllPointMarkers,
    };
})();
