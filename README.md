# SynthoCAD

Describe a part in plain English and get an exact 3D CAD model (STEP file). You can then edit it by typing, or by changing numbers in a panel.

```
"a 60 × 40 × 10 mm plate with a 10 mm hole"  →  AI writes a structured description (JSON)
                                             →  CadQuery builds the geometry
                                             →  the model is checked against your request
                                             →  STEP file + 3D view
```

For how it works inside, see [PROJECT_DOCUMENTATION.md](PROJECT_DOCUMENTATION.md).

## Run it

You need Python 3.10 or newer, and a [Gemini API key](https://aistudio.google.com/apikey) for the AI features.

1. Create a file named `.env` in this folder. Never commit it.

   ```
   GEMINI_API_KEY=your_key_here
   GEMINI_MODEL=gemini-2.5-flash
   ```

2. Start the app.

   **macOS:** double-click `start_demo.command`. It installs what is needed, finds a free port and opens the browser.

   **Any system:**

   ```bash
   python -m venv .venv
   source .venv/bin/activate          # Windows: .venv\Scripts\activate
   pip install -r backend/requirements.txt
   python backend/api/app.py          # http://localhost:5050
   ```

The same server provides the web page and the API. The 3D viewer loads its libraries from the internet.

| Setting (environment variable) | Default | Meaning |
|---|---|---|
| `PORT` | `5050` | Port to listen on. Avoid 5000 on macOS: AirPlay uses it. |
| `HOST` | `127.0.0.1` | Address to listen on. There is no login, so keep it local. |
| `ALLOWED_HOSTS` | local names only | Host names accepted when `HOST` is opened up |

## Use it from the command line

```bash
python backend/cli.py "a 60x40x10 mm plate with a 12 mm hole in the centre"
python backend/cli.py templates/mechanical/flange.json
```

Files are written to `outputs/step`, `outputs/py` and `outputs/json`.

## Develop

```bash
pip install -r backend/requirements-dev.txt
python -m pytest            # fast tests, offline
python -m pytest -m slow    # builds all 355 templates
```

After editing files in `templates/`, rebuild their STEP files and thumbnails:

```bash
python backend/scripts/build_template_assets.py
```

| Folder | Contents |
|---|---|
| `frontend/` | Web page (plain HTML, CSS and JavaScript) |
| `backend/api/` | Flask server and routes |
| `backend/core/` | Text to model: prompts, JSON schema, code generation, checks |
| `backend/step_editor/` | Analysing, editing and drawing STEP files |
| `backend/services/` | Gemini, templates, parameters, cleanup |
| `templates/` | Prebuilt part library |
| `demo/` | Sample STEP files |
| `tests/` | Automated tests |
| `outputs/` | Generated files |
