"""Generate a STEP model from the command line.

    python backend/cli.py "a 60x40x10 mm plate with a 12 mm hole in the centre"
    python backend/cli.py templates/mechanical/flange.json
"""
import argparse
import json
import sys
from pathlib import Path

BACKEND_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(BACKEND_DIR))

from dotenv import load_dotenv

load_dotenv(BACKEND_DIR.parent / ".env")

from core.main import SynthoCadPipeline
from services.template_asset_builder import _normalize_template_primitives


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("source", help="a description in plain English, or a path to an SCL .json file")
    source = parser.parse_args().source

    pipeline = SynthoCadPipeline()
    if source.lower().endswith(".json"):
        data = _normalize_template_primitives(json.loads(Path(source).read_text(encoding="utf-8")))
        result = pipeline.process_from_json(data, open_freecad=False)
    else:
        result = pipeline.process_from_prompt(source, open_freecad=False)

    if result["status"] != "success":
        error = result.get("error")
        print(f"Failed: {error.get('message', error) if isinstance(error, dict) else error}", file=sys.stderr)
        return 1

    print(f"STEP:   {result['step_file']}")
    print(f"Script: {result['py_file']}")
    print(f"Size:   {' x '.join(str(v) for v in result['geometry']['bbox_mm'])} mm")
    for warning in result["warnings"]:
        print(f"Warning: {warning}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
