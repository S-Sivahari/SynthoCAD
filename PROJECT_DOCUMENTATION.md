# SynthoCAD: Project Documentation

SynthoCAD turns **plain English into 3D CAD models** and lets you **edit existing CAD files** from a web page. The output is a STEP file, the standard format that CAD tools such as FreeCAD, Fusion 360 and SolidWorks can open.

---

## 1. Explain it in one minute

> "Drawing a part in CAD software takes training. In SynthoCAD you type *'a 60 × 40 × 10 mm plate with a 10 mm hole'*. An AI model converts that sentence into a structured description. Our code turns the description into a real 3D model, checks that the geometry is valid, and shows it in the browser. You can then change it by typing, or by editing numbers in a side panel."

**The key design idea:** the AI never draws geometry itself. It only produces a **structured description** (JSON). Our own code builds the geometry from it using a real CAD engine, so dimensions are exact when the description is correct.

---

## 2. Words you need to know

| Term | Meaning |
|---|---|
| **STEP file** (`.step`, `.stp`) | Standard 3D CAD file that stores exact surfaces, not just triangles |
| **CadQuery** | Python library for building CAD models with code |
| **OpenCASCADE (OCCT / OCP)** | The geometry engine underneath CadQuery |
| **B-Rep** (Boundary Representation) | A solid described by its faces, edges and corners |
| **SCL JSON** | SynthoCAD's own JSON format for describing a part |
| **LLM** | Large language model; this project uses Google Gemini |
| **Face ID** (`f0`, `f1`, …) | A number given to each surface so it can be selected and edited |

---

## 3. Features

| Feature | What it does | Needs AI? |
|---|---|---|
| **Text to model (Workflow tab)** | Builds a part from a sentence | Yes (plain box, cylinder and tube also work without it) |
| **B-Rep generation (B-Rep Gen tab)** | Builds a part as a sequence of operations | Yes |
| **Upload STEP** | Opens your own file | No |
| **3D viewer** | Rotate, zoom, wireframe, preset views | No |
| **7-view preview** | Isometric, top, bottom, front, back, left, right images | No |
| **Parameters panel** | Change hole or boss radius and position; move or resize flat faces | No |
| **Text editing** | "Make the hole 8 mm diameter", "make the plate 5 mm thicker", "fillet the top edges by 2 mm" | Only for complex requests (simple ones are handled by built-in rules) |
| **Face groups and named points** | Name faces or points and refer to them in edit prompts | Used with text editing |
| **Prebuilt models** | A library of 355 parts, all built and ready | No |
| **File tabs** | View the JSON, Python code and STEP file | No |

---

## 4. Architecture

```
┌─────────────────────────── BROWSER (frontend/) ───────────────────────────┐
│  index.html  +  app.js (screens)  +  api.js (server calls)                │
│  step-viewer.js : Three.js 3D view, reads STEP files in the browser       │
└───────────────────────────────────┬───────────────────────────────────────┘
                                    │  HTTP (JSON and file uploads)
┌───────────────────────────────────▼───────────────────────────────────────┐
│                     FLASK SERVER (backend/api/)                           │
│   generate │ edit │ parameters │ templates │ viewer │ cleanup             │
└──────┬──────────────────────┬──────────────────────────┬──────────────────┘
       │                      │                          │
┌──────▼───────┐      ┌───────▼────────┐        ┌────────▼─────────┐
│  GENERATION  │      │    EDITING     │        │    TEMPLATES     │
│   core/      │      │  step_editor/  │        │ templates/ (JSON)│
└──────┬───────┘      └───────┬────────┘        └──────────────────┘
       │                      │
       ├──────────┬───────────┤
       │          │           │
┌──────▼───┐  ┌───▼───────────▼───┐
│  Gemini  │  │ CadQuery / OCCT   │ ──►  outputs/  (STEP, JSON, Python, images)
│  (cloud) │  │ (geometry engine) │
└──────────┘  └───────────────────┘
```

One Flask server serves both the web page and the API. There is no database: results are stored as files.

---

## 5. Workflows

### 5.1 Text to model (Workflow tab)

```
 Your sentence
      │
 1. Check the prompt      Is it about a shape? Does it include numbers?
      │
 2. Build the AI request  Rules + file format
      │
 3. Gemini                Returns SCL JSON
      │
 4. Validate and repair   Check against the schema, fix small mistakes
      │
 5. Generate code         JSON → CadQuery Python script
      │
 6. Run the script        In a separate process, with a time limit
      │
 7. Check the geometry    Is there a valid solid with volume?
      │
 8. Compare with request  Are the stated sizes there? Right number of holes, all the way
      │                   through, right distance from the edge? One connected piece?
      │
      ├── No  → tell Gemini what is wrong and retry (up to 3 attempts)
      └── Yes → STEP file → 3D viewer and parameters panel
```

If no attempt matches completely, the closest one is shown **with a warning** saying what differs.

If Gemini is unavailable, plain boxes, cylinders and tubes are built locally. Anything more complex shows an error instead of guessing.

**Example SCL JSON** (80 × 50 × 8 mm plate with a 12 mm hole):

```json
{
  "final_name": "Plate_With_Hole",
  "final_shape": "Plate",
  "units": "mm",
  "parts": {
    "part_1": {
      "coordinate_system": { "Euler Angles": [0, 0, 0], "Translation Vector": [0, 0, 0] },
      "sketch": { "face_1": {
        "loop_1": {
          "line_1": { "Start Point": [0, 0],   "End Point": [80, 0] },
          "line_2": { "Start Point": [80, 0],  "End Point": [80, 50] },
          "line_3": { "Start Point": [80, 50], "End Point": [0, 50] },
          "line_4": { "Start Point": [0, 50],  "End Point": [0, 0] }
        },
        "loop_2": { "circle_1": { "Center": [40, 25], "Radius": 6 } }
      } },
      "extrusion": {
        "extrude_depth_towards_normal": 8,
        "extrude_depth_opposite_normal": 0,
        "sketch_scale": 1,
        "operation": "NewBodyFeatureOperation"
      },
      "description": { "name": "Plate", "shape": "Box", "length": 80, "width": 50, "height": 8 }
    }
  }
}
```

Read it as: *draw an outline* (`loop_1`), *add a circle inside it* (`loop_2` becomes a hole), then *extrude 8 mm upward*.

A part can be made by **extrusion** (push a 2D sketch into 3D), **revolve** (spin a profile around an axis) or a **hole feature**. Extra parts are joined to, cut from or intersected with the first one.

### 5.2 B-Rep generation (B-Rep Gen tab)

```
 Sentence → Gemini → list of operations → run in isolated process → check → STEP
                            ▲                                          │
                            └──────── retry with the error ────────────┘
```

Available operations: create box, cylinder, cone or sphere; cut, union or intersect; repeating patterns (linear, circular, parabolic); fillet and chamfer.

Example for a flange: *create cylinder → cut centre bore → repeat a bolt hole 6 times in a circle*.

### 5.3 Workflow vs B-Rep

| | Workflow | B-Rep Gen |
|---|---|---|
| AI produces | A description of sketches and features | A step-by-step list of operations |
| Good for | Profiles, extrusions, revolved parts | Parts built from simple solids, repeated holes |
| "Up" direction | Z | Z |
| Shows | JSON and Python code | Operation timeline |

### 5.4 Editing by text

```
 STEP file + "change the hole diameter to 16mm"
      │
 1. Analyse      Find every cylinder and flat face, assign face IDs,
      │          group split faces into whole holes and bosses, label top/bottom/sides
 2. Interpret    a) Built-in rules: clear, simple prompts → exact action, no AI call
      │          b) Otherwise Gemini (or Qwen) picks the action from the face list
 3. Safety check Correct common AI mistakes (diameter vs radius, "by" vs "to", wrong sign)
      │
 4. Apply        Change the geometry directly with OpenCASCADE
      │
 5. Verify       Valid solid, something actually changed, no loose pieces → new STEP file
      │
 6. Report       "Hole f6: diameter 10 → 16 mm" shown in the app; the edited file is
                 loaded so the next edit continues from it
```

Actions: resize a hole or boss, move it, delete a feature, push or pull a flat face, add a hole, boss, cylinder or cone, fillet or chamfer edges.

The AI only **chooses the action**. The original file is modified directly, not redrawn.

**Prompts that work without AI** (exact, instant, no quota used). Coordinates are in mm in the model's own frame; the plate demo runs from (0, 0) to (60, 40).

| Change | Example prompts |
|---|---|
| Hole size | `make the hole 8 mm diameter`, `make the hole 8mm`, `set hole radius to 3`, `increase the hole diameter by 2 mm`, `make the hole 20% bigger`, `double the hole size` |
| Remove | `remove the hole`, `fill the hole`, `remove all holes`, `delete hole f6` |
| Move | `move the hole to (15, 20)`, `move the hole to the centre`, `move the hole by 10 mm along x` |
| Thickness / size | `make the plate 5 mm thicker`, `make it 4 mm thinner`, `make the plate 20mm thick`, `make it 10 mm longer`, `make the plate 5 mm wider` |
| Add | `add a 6 mm hole at (10, 10)`, `add a 4 mm hole 3 mm deep at (10, 30)`, `add an 8 mm pin 12 mm tall at (45, 20)` |
| Edges | `fillet the top edges by 2 mm`, `chamfer all edges by 1 mm`, `round the vertical edges by 3 mm` |
| By face ID | `make hole f211 9 mm diameter`, `extrude f2 by 5 mm`, `push f5 in by 3 mm` |

When a part has several holes, say which one: by face ID (`f3`), or with `largest`, `smallest`, or `all`. Requests that combine two changes ("make it thinner and remove the hole") or need reasoning ("move the hole 10 mm closer to the left edge") go to the AI.

### 5.5 Editing with the Parameters panel (no AI)

```
 Upload → analyse faces → panel shows values → you change a number
        → Regenerate → geometry changed directly → new STEP file
```

Face numbers can change after each regeneration, so check the panel again before the next edit.

### 5.6 Prebuilt models

Each template is a JSON file in `templates/` with a prebuilt STEP file and thumbnail. Clicking one loads it into the viewer, ready to edit.

| Category | Definitions |
|---|---|
| Automotive | 165 |
| Fasteners | 52 |
| Power transmission | 33 |
| Fluid power | 32 |
| Structural | 29 |
| Mechanical | 15 |
| Tooling | 11 |
| Basic | 5 |
| Electrical, piping, enclosures, linkages, patterns | 13 |

---

## 6. Folder structure

```
SynthoCAD/
├── frontend/                  Web page (plain HTML, CSS, JavaScript)
│   ├── index.html
│   ├── css/style.css
│   └── js/
│       ├── app.js             Screen logic
│       ├── api.js             Calls to the server
│       └── step-viewer.js     3D viewer
├── backend/
│   ├── cli.py                 Command-line use
│   ├── api/                   Flask server
│   │   ├── app.py             Start point
│   │   └── routes/            One file per API group
│   ├── core/                  Generation
│   │   ├── main.py            Workflow pipeline
│   │   ├── cadquery_generator.py   JSON → Python code
│   │   ├── schema_loader.py   Instructions sent to the AI
│   │   ├── scl_schema.json    Definition of the SCL format
│   │   ├── geometry_check.py  Rejects empty or invalid models
│   │   ├── request_check.py   Compares the model with the request
│   │   ├── brep_generator.py  B-Rep planning
│   │   └── brep_engine.py     B-Rep execution
│   ├── step_editor/           Analysis, editing, preview
│   │   ├── step_analyzer.py   Finds faces and features
│   │   ├── shape_recognizer.py    Guesses the overall shape
│   │   ├── edit_rules.py      Understands simple edit prompts without AI
│   │   ├── step_executor.py   Checks and applies edit actions
│   │   ├── direct_edit.py     Applies panel edits
│   │   └── step_renderer.py   Preview images
│   ├── services/              Gemini, templates, parameters, cleanup
│   ├── validators/            Prompt and JSON checks
│   └── utils/                 Logging, errors, security
├── templates/                 Part library
├── demo/                      Sample STEP files for demos
├── tests/                     Automated tests
└── outputs/                   Generated files
```

---

## 7. Technology

| Layer | Used |
|---|---|
| Frontend | HTML, CSS, JavaScript (no framework), Three.js, occt-import-js |
| Backend | Python, Flask |
| CAD engine | CadQuery on OpenCASCADE |
| AI | Google Gemini (`gemini-2.5-flash`) |
| Validation | JSON Schema |
| Testing | pytest |

---

## 8. Main API endpoints

All start with `/api/v1`.

| Endpoint | Purpose |
|---|---|
| `POST /generate/from-prompt` | Text to model |
| `POST /generate/from-json` | SCL JSON to model |
| `POST /generate/brep` | B-Rep generation |
| `POST /edit/from-step` | Edit a file by text |
| `POST /edit/preview` | 7-view preview |
| `POST /edit/upload` | Upload a STEP file |
| `GET /parameters/ocp/<file>` | List editable faces |
| `POST /parameters/regenerate-ocp/<file>` | Apply panel edits |
| `GET /templates/catalog` | Template library |
| `GET /health` | Server status |

---

## 9. Reliability and safety

- **Geometry check:** empty or invalid models are reported as errors, not success.
- **Request check:** stated sizes and hole counts, depths and edge distances are measured on the finished model. Features that miss the part are reported.
- **Retry with feedback:** the AI is told what went wrong and tries again.
- **Isolated execution:** model building and hole or boss edits run in separate processes, so a crash there does not stop the server.
- **Local only:** the server accepts connections from your own computer by default. It has no login.
- **Input cleaning:** file paths are restricted, and text is made safe before it is written into generated code.
- **Clear quota messages:** if the AI limit is used up, the app says so.

---

## 10. How to run it

1. Install Python 3.10 or newer.
2. Create a file named `.env` in the project folder:
   ```
   GEMINI_API_KEY=your_key_here
   GEMINI_MODEL=gemini-2.5-flash
   ```
3. On macOS, run `./start_demo.command`. It installs the requirements, starts the server and opens the browser.
4. If the browser does not open, use the address shown in the terminal (normally `http://localhost:5050`). The 3D viewer needs an internet connection.

Never share or commit the `.env` file.

Tests (offline, no AI calls):

```bash
uv pip install --python .venv-demo/bin/python -r backend/requirements-dev.txt
.venv-demo/bin/python -m pytest
```

---

## 11. Demo script

1. **Prebuilt models:** open a category and click a part.
2. **Clock model:** upload `demo/clock_movement_demo.step` and click **Render 3D**. In the panel, change a mounting hole radius from 2 to 3 and regenerate. It is a display model; the gears do not turn.
3. **Text editing:** upload `demo/plate_with_hole.step`, open **Edit Controls** and run these one after another (each continues from the last result, no AI needed): `make the hole 16 mm diameter`, `make the plate 5 mm thicker`, `add a 6 mm hole at (10, 10)`, `add an 8 mm pin 12 mm tall at (45, 30)`. On the clock: `make hole f211 9 mm diameter` or `remove all holes`.
4. **Generation:** type `Create a flange 80mm outer diameter, 10mm thick, 30mm center bore, with six 8mm bolt holes on a 60mm bolt circle`.

---

## 12. Current limitations

Be upfront about these if asked.

- **AI results are not guaranteed.** In live tests, common parts (plates, flanges, stepped shafts, brackets, nuts, pulleys) came out exactly right after the AI instructions were tuned on them. A rectangular tube with holes in its top wall still failed, with a warning. Expect more mistakes on unfamiliar shapes.
- Gemini is sometimes overloaded. The app retries for a while, then asks you to try again.
- The request check compares sizes, hole counts, through holes and edge distances. It **cannot confirm that every feature is in the right place**, so look at the model before using it.
- The free Gemini tier allows a limited number of requests per day.
- Text editing changes one kind of feature at a time well; it cannot add slots or text, and holes are always drilled straight down (along -Z) from the top.
- The Qwen (local AI) option needs Ollama and applies only to editing. Simple edit prompts work with either option, because the built-in rules handle them first.
- The templates are simplified display parts, not manufacturing drawings. All 355 build, but 47 consist of several separate bodies, and some of those are meant to be one piece.
- Parameter editing does not cover cones, spheres or fillets.
- Large or multi-part STEP assemblies have not been properly tested.
- Face groups, named points, history and drag and drop have not been tested.

**Possible next steps:** support a local AI for generation, join up the multi-body templates, and add STL export and undo.

---

## 13. Questions you may be asked

**Does the AI draw the model?**
No. It writes a structured description or picks an edit action. CadQuery builds the geometry.

**Why use JSON instead of letting the AI write Python?**
JSON can be checked against a fixed format before anything runs, which is safer and easier to correct.

**How do you know the result is valid?**
The exported file is read back and checked for a valid solid with volume. The stated sizes and holes are then measured and compared with the request. A person should still look at the result.

**Does it work without internet?**
Not fully. The AI features and the 3D viewer libraries need it.

**What is the difference between STEP and STL?**
STEP keeps exact surfaces that can be edited. STL stores only triangles.

**What was the hardest part?**
Making AI output dependable: clear unit rules, validation, geometry checks and retries.
