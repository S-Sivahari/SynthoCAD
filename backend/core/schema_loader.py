"""Schema Loader — single source of truth for SCL schema and LLM prompts.

Loads ``scl_schema.json`` once at import time and exposes helpers that build
context-specific LLM prompts from the real schema (definitions, examples,
llm_instructions, validation_rules, etc.).

Every module that needs the schema or an LLM prompt should import from here
instead of hardcoding its own copy.
"""

import json
import logging
from pathlib import Path
from typing import Dict, Any, Optional

logger = logging.getLogger(__name__)

# ── Load schema once ────────────────────────────────────────────────────────

_SCHEMA_PATH = Path(__file__).parent / "scl_schema.json"

def _load_schema() -> Dict[str, Any]:
    """Read and parse the canonical SCL schema JSON."""
    if not _SCHEMA_PATH.exists():
        raise FileNotFoundError(f"SCL schema not found at {_SCHEMA_PATH}")
    with open(_SCHEMA_PATH, "r", encoding="utf-8") as fh:
        return json.load(fh)

SCL_SCHEMA: Dict[str, Any] = _load_schema()

# ── Prompt builders ─────────────────────────────────────────────────────────

def _format_definitions(schema: Dict[str, Any]) -> str:
    """Render the definitions block into a human-readable section."""
    defs = schema.get("definitions", {})
    if not defs:
        return ""
    lines = ["=== SCL JSON DEFINITIONS ==="]
    for name, defn in defs.items():
        desc = defn.get("description", "")
        lines.append(f"\n{name}: {desc}")
        props = defn.get("properties", {})
        for prop_name, prop_info in props.items():
            prop_desc = prop_info.get("description", "")
            prop_type = prop_info.get("type", prop_info.get("$ref", ""))
            enum_vals = prop_info.get("enum", [])
            constraint = ""
            if enum_vals:
                constraint = f"  enum={enum_vals}"
            elif prop_info.get("minimum") is not None or prop_info.get("maximum") is not None:
                constraint = f"  range=[{prop_info.get('minimum', '')}, {prop_info.get('maximum', '')}]"
            lines.append(f"  • {prop_name} ({prop_type}){constraint}: {prop_desc}")
        # oneOf constraints
        one_of = defn.get("oneOf", [])
        if one_of:
            lines.append("  oneOf constraints:")
            for alt in one_of:
                req = alt.get("required", [])
                lines.append(f"    - requires: {req}")
    return "\n".join(lines)


def _deep_strip_comments(obj):
    """Recursively remove all '_comment' keys so they never appear in the
    serialised examples that are fed to the LLM — preventing the model from
    copying the pattern into its own output."""
    if isinstance(obj, dict):
        return {k: _deep_strip_comments(v) for k, v in obj.items() if k != "_comment"}
    if isinstance(obj, list):
        return [_deep_strip_comments(item) for item in obj]
    return obj


def _format_examples(schema: Dict[str, Any]) -> str:
    """Render the embedded examples into a prompt section.
    All _comment keys are removed at every nesting level so the LLM
    never sees the pattern and is not tempted to copy it."""
    examples = schema.get("examples", [])
    if not examples:
        return ""
    lines = ["\n=== SCHEMA EXAMPLES (valid SCL JSON — study structure only) ==="]
    for i, ex in enumerate(examples, 1):
        comment = ex.get("_comment", f"Example {i}")
        lines.append(f"\n--- {comment} ---")
        clean = _deep_strip_comments(ex)
        lines.append(json.dumps(clean, indent=2))
    return "\n".join(lines)


def _format_llm_instructions(schema: Dict[str, Any]) -> str:
    """Render the llm_instructions section into a structured prompt."""
    instructions = schema.get("llm_instructions", {})
    if not instructions:
        return ""
    lines = ["\n=== LLM INSTRUCTIONS ==="]

    # Overview
    overview = instructions.get("overview", "")
    if overview:
        lines.append(f"\n{overview}")

    # NL to JSON conversion steps
    nl_steps = instructions.get("nl_to_json_conversion", {})
    if nl_steps:
        lines.append("\n--- NL-to-JSON Conversion Steps ---")
        for step_key in sorted(nl_steps.keys()):
            step = nl_steps[step_key]
            desc = step.get("description", "")
            lines.append(f"\n{step_key}: {desc}")
            for sub_key, sub_val in step.items():
                if sub_key == "description":
                    continue
                if isinstance(sub_val, dict):
                    for k, v in sub_val.items():
                        lines.append(f"  {k}: {v}")
                elif isinstance(sub_val, list):
                    for item in sub_val:
                        lines.append(f"  - {item}")
                else:
                    lines.append(f"  {sub_key}: {sub_val}")

    # Parametric modeling philosophy
    philosophy = instructions.get("parametric_modeling_philosophy", {})
    if philosophy:
        lines.append("\n--- Parametric Modeling Philosophy ---")
        for key, val in philosophy.items():
            if isinstance(val, dict):
                lines.append(f"\n{key}:")
                for k, v in val.items():
                    if isinstance(v, list):
                        for item in v:
                            lines.append(f"    {item}")
                    elif isinstance(v, dict):
                        for kk, vv in v.items():
                            lines.append(f"    {kk}: {vv}")
                    else:
                        lines.append(f"  {k}: {v}")
            else:
                lines.append(f"  {key}: {val}")

    # Advanced inference rules
    rules = instructions.get("advanced_inference_rules", {})
    if rules:
        lines.append("\n--- Advanced Rules ---")
        for rule_key, rule_val in rules.items():
            desc = rule_val.get("description", "")
            lines.append(f"\n{rule_key}: {desc}")
            for k, v in rule_val.items():
                if k == "description":
                    continue
                if isinstance(v, dict):
                    for kk, vv in v.items():
                        lines.append(f"  {kk}: {vv}")
                elif isinstance(v, list):
                    for item in v:
                        lines.append(f"  - {item}")
                else:
                    lines.append(f"  {k}: {v}")

    # Common patterns catalog
    patterns = instructions.get("common_patterns_catalog", {})
    if patterns:
        lines.append("\n--- Common Patterns ---")
        for name, info in patterns.items():
            use_case = info.get("use_case", "")
            parts = info.get("parts", "")
            lines.append(f"  {name}: {parts} part(s) — {use_case}")

    # Troubleshooting
    troubleshooting = instructions.get("troubleshooting", {})
    if troubleshooting:
        lines.append("\n--- Troubleshooting ---")
        for issue, fix in troubleshooting.items():
            lines.append(f"  {issue}: {fix}")

    return "\n".join(lines)


def _format_validation_rules(schema: Dict[str, Any]) -> str:
    """Render validation rules into a checklist section."""
    instructions = schema.get("llm_instructions", {})
    rules = instructions.get("validation_rules", [])
    if not rules:
        return ""
    lines = ["\n=== VALIDATION RULES ==="]
    for rule in rules:
        lines.append(f"  {rule}")
    return "\n".join(lines)


# ── Public prompt builders ──────────────────────────────────────────────────

# One unit convention, matching what CadQueryGenerator actually does. The
# schema's older "normalized 0-1" guidance is deliberately not sent to the LLM.
_GENERATION_PREAMBLE = """You are an expert parametric CAD engineer. Convert natural language descriptions into valid SCL (SynthoCAD Language) JSON.

OUTPUT: a single raw JSON object only. No markdown, comments, "_comment" keys or trailing commas.

UNITS (follow exactly):
- Every length is a real value in millimetres. Never normalise or rescale a dimension.
- "sketch_scale" is always 1.
- Always include "units": "mm", "final_name" and "final_shape".

COORDINATES:
- Z is up.
- sketch + extrusion: the sketch lies in the XY plane at the Translation Vector and extrudes towards +Z. A part 50 mm tall has extrude_depth_towards_normal 50.
- loop_1 of a face is the outer outline. Additional loops in the SAME face become holes in it. Each loop is closed.
- Both "sketch" and "revolve_profile" are nested as face_1 -> loop_1 -> line_1, line_2, ... Never put a loop directly inside them: "revolve_profile": {"face_1": {"loop_1": {"line_1": {"Start Point": [0, 0], "End Point": [10, 0]}}}}
- revolve_profile + revolve: profile points are [radius, height] pairs; height runs along +Z. Draw the closed half cross-section on the positive-radius side, with axis [0,0,1] and origin [0,0,0].
- hole_feature: a cylinder at position [x, y] that cuts from the Translation Vector towards +Z for "depth" mm.
- Euler Angles [90, 0, 0]: sketch X -> +X, sketch Y -> +Z, and the extrusion goes towards -Y. A depth D starting at Translation Vector Y = D fills y = 0 to y = D (the Y offset must equal the extrusion depth).
- Euler Angles [0, 90, 0]: sketch X -> -Z, sketch Y -> +Y, and the extrusion goes towards +X.
- Stack round parts (stepped shafts, pins, hubs) along +Z with Euler Angles [0, 0, 0], unless another direction is requested: each section's Translation Vector Z is the total length of the sections before it.
- A boss or pin H mm tall on a plate T mm thick is measured from the plate's top face: Translation Vector Z = T, depth = H, unless the prompt gives a total height.
- A groove around a round part is never a separate sideways cut. Make the whole part ONE revolve whose [radius, height] outline includes the groove. Outer radius R, bore radius B (0 if solid), length W, groove from height P to Q with floor radius F:
  (B,0) (R,0) (R,P) (F,P) (F,Q) (R,Q) (R,W) (B,W).
- Build L, U, T and similar constant sections as ONE outline extruded along the part, rather than as separate rotated plates. Go around the outline once, without repeating a point. With Euler Angles [90, 0, 0], Translation Vector [0, D, 0] and extrusion depth D, for overall width W, height H and wall T:
  L section: (0,0) (W,0) (W,T) (T,T) (T,H) (0,H).
  U section, open at the top: (0,0) (W,0) (W,H) (W-T,H) (W-T,T) (T,T) (T,H) (0,H).
- Regular polygons (hex nuts, bolt heads) use one "polygon_1" in their loop: {"Center": [0, 0], "Sides": 6, "Across Flats": 13}. Never compute the corners yourself.
- For features on side walls (for example holes through a vertical bracket leg), set Euler Angles so the extrusion direction is normal to that wall, and work out the Translation Vector so the tool passes fully through the material.

STRUCTURE:
- Parts are numbered part_1, part_2, ... and applied in order.
- Each part has exactly one of: sketch + extrusion, revolve_profile + revolve, or hole_feature.
- "operation" goes inside "extrusion" or "revolve", never directly on the part.
- part_1 uses NewBodyFeatureOperation. Later parts use JoinFeatureOperation, CutFeatureOperation or IntersectFeatureOperation.
- Every cut must overlap existing material. Before writing a cut, check the X, Y and Z range of the material it should remove.
- Through holes must span the full thickness of the material at that spot.
- Joined parts must touch or overlap so the result is one solid.
- The overall bounding box must match the requested outer dimensions exactly.
"""

_GENERATION_EXAMPLE = {
    "final_name": "Plate_With_Hole", "final_shape": "Plate", "units": "mm",
    "parts": {"part_1": {
        "coordinate_system": {"Euler Angles": [0, 0, 0], "Translation Vector": [0, 0, 0]},
        "sketch": {"face_1": {
            "loop_1": {
                "line_1": {"Start Point": [0, 0], "End Point": [80, 0]},
                "line_2": {"Start Point": [80, 0], "End Point": [80, 50]},
                "line_3": {"Start Point": [80, 50], "End Point": [0, 50]},
                "line_4": {"Start Point": [0, 50], "End Point": [0, 0]},
            },
            "loop_2": {"circle_1": {"Center": [40, 25], "Radius": 6}},
        }},
        "extrusion": {
            "extrude_depth_towards_normal": 8, "extrude_depth_opposite_normal": 0,
            "sketch_scale": 1, "operation": "NewBodyFeatureOperation",
        },
        "description": {"name": "Plate", "shape": "Box", "length": 80, "width": 50, "height": 8},
    }},
}


def build_generation_prompt() -> str:
    """Build the system prompt for NL → SCL JSON generation."""
    sections = [
        _GENERATION_PREAMBLE,
        _format_definitions(SCL_SCHEMA),
        "\n=== EXAMPLE: 80 x 50 x 8 mm plate with a 12 mm hole ===",
        json.dumps(_GENERATION_EXAMPLE),
    ]
    return "\n".join(s for s in sections if s)


def build_edit_prompt() -> str:
    """Build the system prompt for STEP-editing workflows.

    This replaces the old hardcoded ``EDIT_SYSTEM_PROMPT`` in
    ``step_editor/edit_pipeline.py``.  It includes the full schema context
    so the LLM can produce accurate SCL JSON when transforming existing
    STEP geometry.
    """
    preamble = (
        "You are an expert parametric CAD engineer converting existing STEP "
        "geometry into editable SCL (SynthoCAD Language) JSON.\n\n"
        "ABSOLUTE OUTPUT CONTRACT — VIOLATIONS WILL BREAK THE PIPELINE:\n"
        "• Output ONLY a single raw JSON object.\n"
        "• Start with { and end with } — nothing before or after.\n"
        "• NO markdown fences (no ```json, no ```).\n"
        "• NO comments of any kind — // single-line, /* block */, or \"_comment\" keys are ALL forbidden.\n"
        "• NO trailing commas after the last item in any object or array.\n"
        "• NO explanation, NO preamble, NO notes outside the JSON object.\n\n"
        "STRUCTURAL RULES:\n"
        "1. Always include \"units\": \"mm\".\n"
        "2. The JSON MUST have a \"parts\" key with at least \"part_1\".\n"
        "3. \"part_1\" MUST use \"NewBodyFeatureOperation\" inside extrusion.operation or revolve.operation.\n"
        "4. Each part needs EXACTLY ONE of: sketch+extrusion, revolve_profile+revolve, or hole_feature.\n"
        "5. Sketch coordinates are normalized (0.0-1.0), then sketch_scale converts to real mm.\n"
        "6. The 'operation' property MUST be inside 'extrusion' or 'revolve', NOT on the part itself.\n"
        "7. Valid operations: NewBodyFeatureOperation (part_1 only), JoinFeatureOperation, CutFeatureOperation, IntersectFeatureOperation.\n\n"
        "COMMON MISTAKE TO AVOID:\n"
        "❌ WRONG: \"part_2\": { \"operation\": \"CutFeatureOperation\", \"sketch\": {...} }\n"
        "✅ CORRECT: \"part_2\": { \"sketch\": {...}, \"extrusion\": { \"operation\": \"CutFeatureOperation\", ... } }\n\n"
    )
    sections = [
        preamble,
        _format_definitions(SCL_SCHEMA),
        _format_examples(SCL_SCHEMA),
        _format_llm_instructions(SCL_SCHEMA),
        _format_validation_rules(SCL_SCHEMA),
    ]
    return "\n".join(s for s in sections if s)


def get_schema() -> Dict[str, Any]:
    """Return the loaded SCL schema dict (read-only reference)."""
    return SCL_SCHEMA
