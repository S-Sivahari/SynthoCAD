import json
import os
import re
import sys
import subprocess
import tempfile
from pathlib import Path
from typing import Dict, Any, Tuple, Optional
import logging

sys.path.append(str(Path(__file__).parent.parent))

from validators.prompt_validator import PromptValidator
from validators.json_validator import validate_json, validate_json_detailed, repair_json
from core.cadquery_generator import CadQueryGenerator
from services.parameter_extractor import ParameterExtractor
from services.parameter_updater import ParameterUpdater
from services.freecad_instance_generator import FreeCADInstanceGenerator
from services.gemini_service import call_gemini, GeminiQuotaError, GeminiResponseError
from services.error_recovery_service import ErrorRecoveryService, RetryConfig, RetryableError
from services.template_index import TemplateIndex
from utils.errors import *
from utils.logger import pipeline_logger
from utils.security import safe_name
from core import config
from core.schema_loader import build_generation_prompt
from core.geometry_check import GeometryError, check_step, geometry_warnings
from core.request_check import find_problems


_COMBINE_RE = re.compile(r"^result = result\.(union|cut|intersect)\(wp\)$")
_VOLUME_HELPER = """
def _volume(model):
    return sum(solid.Volume() for solid in model.solids().vals())
"""


def _with_effect_checks(code: str) -> str:
    """Copy of a generated script that also reports features that change nothing.

    A hole placed in empty space is valid geometry, so nothing else notices it.
    """
    lines, label = [], "a feature"
    for line in code.splitlines():
        if line.startswith("# --- part_"):
            label = line.strip("# -")
        match = _COMBINE_RE.match(line)
        if not match:
            lines.append(line)
            continue
        effect = {"cut": "removes no material", "union": "adds no material",
                  "intersect": "changes nothing"}[match.group(1)]
        lines += [
            "_before = _volume(result)",
            line,
            "if abs(_volume(result) - _before) <= 1e-6 * max(_before, 1.0):",
            f"    print({f'NO EFFECT: {label} {effect}; it is probably in the wrong place.'!r})",
        ]
    return "\n".join(lines).replace("import math\n", "import math\n" + _VOLUME_HELPER, 1)


# Words that ask for more than a plain box, cylinder or tube. The built-in
# fallback must refuse these rather than silently drop the feature.
_EXTRA_FEATURE_RE = re.compile(
    r"\b(holes?|bores?|fillets?|chamfers?|rounded|slots?|thread(?:s|ed)?|grooves?|pockets?|"
    r"boss(?:es)?|counter\w+|keyway|patterns?|gear|teeth|flanges?|bracket|taper(?:ed)?|"
    r"notch(?:es)?|cutouts?|ribs?|knurl(?:ed)?|shell|hex(?:agonal)?|stepp?(?:ed|s)?)\b"
)


def _basic_shape_from_prompt(prompt: str) -> Optional[Dict[str, Any]]:
    """Build a small, deterministic SCL model when Gemini cannot handle a basic shape."""
    lower = prompt.lower()
    is_tube = any(word in lower for word in ("tube", "pipe", "hollow cylinder"))
    is_box = any(word in lower for word in ("box", "cube", "cuboid", "block", "rectangular plate"))
    is_cylinder = any(word in lower for word in ("cylinder", "rod", "shaft", "pin"))
    if not (is_tube or is_box or is_cylinder) or _EXTRA_FEATURE_RE.search(lower):
        return None

    number_re = re.compile(r"(?<![\d.])\d+(?:\.\d+)?")
    unit_re = re.compile(r"\s*(millimeters?|mm|centimeters?|cm|inches?|in|meters?|m)\b", re.I)
    factors = {
        "mm": 1.0, "millimeter": 1.0, "millimeters": 1.0,
        "cm": 10.0, "centimeter": 10.0, "centimeters": 10.0,
        "in": 25.4, "inch": 25.4, "inches": 25.4,
        "m": 1000.0, "meter": 1000.0, "meters": 1000.0,
    }
    raw = []
    for match in number_re.finditer(prompt):
        before = prompt[match.start() - 1] if match.start() else ""
        if before.isalpha() and before.lower() != "x":
            continue
        unit_match = unit_re.match(prompt, match.end())
        after_index = unit_match.end() if unit_match else match.end()
        after = prompt[after_index:after_index + 1]
        if after.isalpha() and after.lower() != "x":
            continue
        raw.append((float(match.group()), unit_match.group(1).lower() if unit_match else None))
    # More numbers than the shape has dimensions means the prompt asks for
    # something this generator cannot build.
    if not raw or len(raw) > (2 if is_cylinder and not (is_tube or is_box) else 3):
        return None

    default_unit = next((unit for _, unit in raw if unit), "mm")
    dims = [value * factors.get(unit or default_unit, 1.0) for value, unit in raw]

    # Whether the prompt writes "length 30" or "30mm long" decides which number
    # belongs to a label when both neighbours are numbers.
    first_label = re.search(
        r"\b(?:length|long|width|wide|height|tall|high|thickness|thick|radius|diameter|dia|od|id)\b",
        lower,
    )
    label_first = bool(first_label and first_label.start() < re.search(r"\d", lower).start())

    def labelled_value(labels: str) -> Optional[float]:
        number = r"(?P<value>\d+(?:\.\d+)?)\s*(?P<unit>millimeters?|mm|centimeters?|cm|inches?|in|meters?|m)?"
        patterns = [
            rf"\b(?:{labels})\b\s*(?:is|of|=|:)?\s*{number}(?![A-Za-z])",  # "length 30"
            rf"{number}\s*\b(?:{labels})\b",                                # "30mm long"
        ]
        if not label_first:
            patterns.reverse()
        candidates = (re.search(pattern, lower, re.I) for pattern in patterns)
        match = next((candidate for candidate in candidates if candidate), None)
        if not match:
            return None
        unit = (match.group("unit") or default_unit).lower()
        return float(match.group("value")) * factors.get(unit, 1.0)

    def valid(value: Optional[float]) -> bool:
        return value is not None and 0.1 <= value <= 10000.0

    def fmt(value: float) -> str:
        return f"{value:g}"

    if is_tube:
        outer = labelled_value(r"(?:outer\s*(?:diameter|dia)|od)")
        inner = labelled_value(r"(?:inner\s*(?:diameter|dia)|id)")
        outer_radius = labelled_value(r"outer\s*radius")
        inner_radius = labelled_value(r"inner\s*radius")
        height = labelled_value(r"(?:height|tall|high|length|long)")
        if outer is None and outer_radius is not None: outer = outer_radius * 2
        if inner is None and inner_radius is not None: inner = inner_radius * 2
        if len(dims) >= 3:
            outer = outer or dims[0]
            inner = inner or dims[1]
            height = height or dims[2]
        if not all(valid(value) for value in (outer, inner, height)) or inner >= outer:
            return None
        shape, final_shape = "Tube", "Tube"
        name = f"Tube_OD{fmt(outer)}_ID{fmt(inner)}_H{fmt(height)}"
        profiles = [(outer / 2, "NewBodyFeatureOperation"), (inner / 2, "CutFeatureOperation")]
    elif is_box:
        if "cube" in lower and len(dims) == 1:
            length = width = height = dims[0]
        else:
            length = labelled_value(r"(?:length|long)") or (dims[0] if dims else None)
            width = labelled_value(r"(?:width|wide)") or (dims[1] if len(dims) > 1 else length)
            height = labelled_value(r"(?:height|tall|high|thickness|thick)") or (dims[2] if len(dims) > 2 else None)
        if not all(valid(value) for value in (length, width, height)):
            return None
        shape, final_shape = "Box", "Box"
        name = f"Box_{fmt(length)}x{fmt(width)}x{fmt(height)}"
        profiles = []
    else:
        radius = labelled_value(r"radius")
        diameter = labelled_value(r"(?:diameter|dia)")
        height = labelled_value(r"(?:height|tall|high|length|long)")
        if radius is None and diameter is not None: radius = diameter / 2
        if radius is None and dims: radius = dims[0] / 2
        if height is None and len(dims) > 1: height = dims[1]
        if not valid(radius) or not valid(height):
            return None
        shape, final_shape = "Cylinder", "Cylinder"
        name = f"Cylinder_D{fmt(radius * 2)}_H{fmt(height)}"
        profiles = [(radius, "NewBodyFeatureOperation")]

    parts: Dict[str, Any] = {}
    part_count = 2 if is_tube else 1
    for index in range(part_count):
        part: Dict[str, Any] = {
            "coordinate_system": {"Euler Angles": [0, 0, 0], "Translation Vector": [0, 0, 0]},
            "extrusion": {
                "extrude_depth_towards_normal": height,
                "extrude_depth_opposite_normal": 0,
                "sketch_scale": 1,
                "operation": profiles[index][1] if is_tube else "NewBodyFeatureOperation",
            },
        }
        if is_box:
            part["sketch"] = {"face_1": {"loop_1": {
                "line_1": {"Start Point": [0, 0], "End Point": [length, 0]},
                "line_2": {"Start Point": [length, 0], "End Point": [length, width]},
                "line_3": {"Start Point": [length, width], "End Point": [0, width]},
                "line_4": {"Start Point": [0, width], "End Point": [0, 0]},
            }}}
            description = {"length": length, "width": width, "height": height}
        else:
            radius = profiles[index][0] if is_tube else profiles[0][0]
            part["sketch"] = {"face_1": {"loop_1": {"circle_1": {
                "Center": [0, 0], "Radius": radius,
            }}}}
            description = {"length": radius * 2, "width": radius * 2, "height": height}
        part["description"] = {"name": name, "shape": shape, **description}
        parts[f"part_{index + 1}"] = part

    return {
        "final_name": name,
        "final_shape": final_shape,
        "description": f"{shape} generated from basic shape prompt in millimeters",
        "units": "mm",
        "parts": parts,
    }


class SynthoCadPipeline:

    def __init__(self):
        self.prompt_validator = PromptValidator()
        self.generator = CadQueryGenerator
        self.param_extractor = ParameterExtractor()
        self.param_updater = ParameterUpdater()
        self.freecad = FreeCADInstanceGenerator()
        self.logger = pipeline_logger
        self.template_index = TemplateIndex(config.TEMPLATES_DIR)

        self.error_recovery = ErrorRecoveryService(logger=pipeline_logger)
        self.retry_config = RetryConfig(
            max_attempts=config.RETRY_MAX_ATTEMPTS if hasattr(config, "RETRY_MAX_ATTEMPTS") else 3,
            initial_delay=config.RETRY_INITIAL_DELAY if hasattr(config, "RETRY_INITIAL_DELAY") else 1.0,
            max_delay=config.RETRY_MAX_DELAY if hasattr(config, "RETRY_MAX_DELAY") else 60.0,
            exponential_base=config.RETRY_EXPONENTIAL_BASE if hasattr(config, "RETRY_EXPONENTIAL_BASE") else 2.0,
        )

    def validate_prompt(self, prompt: str) -> Dict[str, Any]:
        self.logger.info("Step 1: Validating prompt")
        is_valid, error_msg, metadata = self.prompt_validator.validate(prompt)

        if not is_valid:
            self.logger.error(f"Prompt validation failed: {error_msg}")
            raise PromptValidationError(error_msg or "Validation failed", metadata)

        self.logger.info("Prompt validated successfully")

        prompt_lower = prompt.lower()
        cad_keyword_matches = sum(1 for kw in self.prompt_validator.cad_keywords if kw in prompt_lower)
        confidence = min(0.95, 0.5 + (cad_keyword_matches * 0.1))

        suggestions = self.prompt_validator.suggest_templates(prompt)

        return {
            "valid": True,
            "confidence": round(confidence, 2),
            "suggestions": suggestions,
            "metadata": metadata or {},
        }

    def generate_json_from_prompt(self, prompt: str, feedback: Optional[str] = None) -> Dict[str, Any]:
        """Step 2: Generate SCL JSON from natural language using LLM.

        Args:
            feedback: Why the previous attempt failed, so the model can fix it.

        Raises:
            LLMUnavailableError: the LLM could not be reached (retrying is pointless).
            JSONGenerationError: the answer was unusable (retrying may help).
        """
        self.logger.info("Step 2: Generating JSON from prompt via LLM")

        system_prompt = build_generation_prompt()

        # Similar library parts serve as examples, if they follow the millimetre convention.
        examples = [
            ex for ex in self.template_index.find_relevant_templates(prompt, max_results=3)
            if not self._scaled_parts(ex) and validate_json_detailed(ex)["valid"]
        ]

        examples_text = ""
        if examples:
            examples_text = "\n\nREFERENCE EXAMPLES (use these as guides for correct structure and scaling):\n"
            for i, ex in enumerate(examples, 1):
                clean = {k: v for k, v in ex.items() if not k.startswith("_")}
                examples_text += f"\nExample {i}:\n{json.dumps(clean, indent=2)}\n"

        retry_section = ""
        if feedback:
            retry_section = (
                "\n\nYOUR PREVIOUS ATTEMPT FAILED. Fix the cause and output the complete "
                f"corrected JSON.\n{feedback}"
            )

        full_prompt = (
            f"{system_prompt}{examples_text}\n\nUSER REQUEST: {prompt}{retry_section}"
            "\n\nGenerate the SCL JSON output:"
        )

        try:
            response_text = call_gemini(
                full_prompt,
                max_tokens=config.GEMINI_MAX_OUTPUT_TOKENS,
                # Vary retries, so a failed answer is not simply repeated.
                temperature=0.5 if feedback else 0.15,
                json_mode=True,
            )
        except GeminiQuotaError as e:
            self.logger.error(str(e))
            raise LLMUnavailableError(str(e))
        except GeminiResponseError as e:
            self.logger.error(f"Unusable LLM response: {e}")
            raise JSONGenerationError(str(e))
        except Exception as e:
            self.logger.error(f"LLM request failed: {e}")
            raise LLMUnavailableError(f"Could not get a response from Gemini: {e}")

        try:
            json_data = json.loads(self._strip_markdown_json(response_text))
            json_data = self._strip_llm_comments(json_data)
            json_data, repairs = repair_json(json_data)
            if repairs:
                self.logger.info(f"Auto-repaired JSON: {repairs}")
            validation = validate_json_detailed(json_data)
        except Exception as e:
            self.logger.error(f"LLM returned unusable JSON: {e}")
            raise JSONGenerationError(f"LLM returned invalid JSON: {e}")

        scaled = self._scaled_parts(json_data)
        if scaled:
            raise JSONGenerationError(
                f"{', '.join(scaled)}: sketch_scale must be 1, with every sketch coordinate "
                "and extrusion depth given directly in millimetres."
            )

        if not validation["valid"]:
            self.logger.warning(f"JSON validation issues: {validation['errors']}")
            raise JSONGenerationError(
                "Gemini returned invalid CAD JSON: " + "; ".join(validation["errors"][:5])
            )

        self.logger.info(f"LLM generated JSON for: {json_data.get('final_name', 'Unknown')}")
        return json_data

    @staticmethod
    def _scaled_parts(json_data: Dict) -> list:
        """Names of parts whose sketch is rescaled instead of given in mm."""
        return [
            name for name, part in (json_data.get("parts") or {}).items()
            if isinstance(part, dict) and part.get("extrusion", {}).get("sketch_scale", 1) != 1
        ]

    def _build_llm_system_prompt(self) -> str:
        return build_generation_prompt()

    def _find_relevant_templates(self, prompt: str) -> list:
        """Load template examples relevant to the user's prompt using template index."""
        return self.template_index.find_relevant_templates(prompt, max_results=3)

    def _strip_markdown_json(self, text: str) -> str:
        """Strip markdown fences, JS comments, trailing commas and extract JSON."""
        text = text.strip()

        if text.startswith("```"):
            lines = text.split("\n")
            lines = lines[1:]
            for i, line in enumerate(lines):
                if line.strip() == "```":
                    lines = lines[:i]
                    break
            text = "\n".join(lines).strip()

        if not text.startswith("{"):
            match = re.search(r"\{[\s\S]*\}", text)
            if match:
                text = match.group()

        # Remove JS single-line comments (// ...)
        text = re.sub(r"//[^\n]*", "", text)
        # Remove JS multi-line comments (/* ... */)
        text = re.sub(r"/\*[\s\S]*?\*/", "", text)
        # Remove trailing commas before } or ]
        text = re.sub(r",\s*([\}\]])", r"\1", text)

        return text

    @staticmethod
    def _strip_llm_comments(data):
        """Recursively remove _comment keys that the LLM copies from schema examples.
        The SCL schema uses additionalProperties:false so they cause validation failures."""
        if isinstance(data, dict):
            return {
                k: SynthoCadPipeline._strip_llm_comments(v)
                for k, v in data.items()
                if k != "_comment"
            }
        if isinstance(data, list):
            return [SynthoCadPipeline._strip_llm_comments(item) for item in data]
        return data

    def validate_json(self, json_data: Dict) -> bool:
        self.logger.info("Step 3: Validating JSON against SCL schema")

        validation = validate_json_detailed(json_data)

        if not validation["valid"]:
            error_msg = "; ".join(validation["errors"][:5])
            self.logger.error(f"JSON validation failed: {error_msg}")
            raise JSONValidationError(f"JSON validation failed: {error_msg}")

        if validation.get("warnings"):
            for w in validation["warnings"]:
                self.logger.warning(f"JSON warning: {w}")

        self.logger.info("JSON validated successfully")
        return True

    def generate_cadquery_code(self, json_data: Dict, output_name: str) -> str:
        """Step 4: Generate CadQuery Python code from SCL JSON."""
        self.logger.info("Step 4: Generating CadQuery Python code")

        try:
            generator = self.generator(json_data, output_name)
            code = generator.generate()

            py_file = config.PY_OUTPUT_DIR / f"{output_name}_generated.py"
            with open(py_file, "w") as f:
                f.write(code)

            self.logger.info(f"Generated Python code: {py_file}")
            return str(py_file)

        except Exception as e:
            raise CodeGenerationError(f"Code generation failed: {str(e)}")

    def execute_cadquery_code(self, py_file: str, output_name: str,
                              report: Optional[Dict[str, Any]] = None) -> str:
        """Step 5: Execute CadQuery code with retry logic.

        The script runs in a scratch folder and its STEP file replaces the real
        one only after the geometry has been verified, so a failed run can
        neither pass off a stale file as success nor destroy a good model.

        Args:
            report: If given, receives "geometry" and "warnings".
        """
        self.logger.info("Step 5: Executing CadQuery code to generate STEP")

        def _execute():
            py_path = Path(py_file)
            if not py_path.is_absolute():
                py_path = config.BASE_DIR / py_path

            if not py_path.exists():
                raise ExecutionError(f"Python file not found: {py_file}")

            step_file = config.STEP_OUTPUT_DIR / f"{output_name}.step"

            with tempfile.TemporaryDirectory(dir=config.STEP_OUTPUT_DIR) as work_dir:
                script = Path(work_dir) / "build_model.py"
                script.write_text(_with_effect_checks(py_path.read_text()))
                result = subprocess.run(
                    [sys.executable, str(script)],
                    capture_output=True,
                    text=True,
                    timeout=config.EXECUTION_TIMEOUT,
                    cwd=work_dir,
                )

                if result.returncode != 0:
                    self.logger.error(f"Execution failed: {result.stderr}")
                    if "temporarily" in result.stderr.lower() or "resource" in result.stderr.lower():
                        raise RetryableError(f"Python execution failed (retryable): {result.stderr}")
                    raise ExecutionError(f"Python execution failed: {result.stderr}")

                produced = Path(work_dir) / step_file.name
                if not produced.exists():
                    raise ExecutionError("STEP file was not created")

                try:
                    geometry = check_step(produced)
                except GeometryError as exc:
                    raise ExecutionError(f"Generated geometry is unusable: {exc}")
                produced.replace(step_file)

            if report is not None:
                skipped = [
                    line[len("WARNING: "):] for line in result.stdout.splitlines()
                    if line.startswith("WARNING: ")
                ]
                report["geometry"] = geometry
                report["ineffective"] = [
                    line[len("NO EFFECT: "):] for line in result.stdout.splitlines()
                    if line.startswith("NO EFFECT: ")
                ]
                report["warnings"] = skipped

            self.logger.info(f"STEP file generated: {step_file} {geometry}")
            return str(step_file)

        try:
            if hasattr(config, "RETRY_ENABLED") and config.RETRY_ENABLED:
                return self.error_recovery.execute_with_retry(
                    _execute, config=self.retry_config, operation_name="cadquery_execution"
                )
            else:
                return _execute()

        except subprocess.TimeoutExpired:
            raise ExecutionError(f"Execution timeout ({config.EXECUTION_TIMEOUT}s)")
        except ExecutionError:
            raise
        except RetryableError as e:
            raise ExecutionError(f"Execution error (retries exhausted): {str(e)}")
        except Exception as e:
            raise ExecutionError(f"Execution error: {str(e)}")

    def extract_parameters(self, py_file: str) -> Dict[str, Any]:
        self.logger.info("Step 6: Extracting editable parameters")

        try:
            params_data = self.param_extractor.extract_from_python(py_file)
            markdown = self.param_extractor.generate_markdown(params_data)

            self.logger.info(f"Extracted {params_data['total_count']} parameters")

            return {
                "parameters": params_data["parameters"],
                "markdown": markdown,
                "total_count": params_data["total_count"],
            }

        except Exception as e:
            self.logger.error(f"Parameter extraction failed: {str(e)}")
            return {
                "parameters": [],
                "markdown": "# No parameters found",
                "total_count": 0,
            }

    def open_in_freecad(self, step_file: str) -> bool:
        self.logger.info("Step 7: Opening STEP file in FreeCAD")

        try:
            self.freecad.open_step_file(step_file, async_mode=True)
            self.logger.info("FreeCAD opened successfully")
            return True

        except Exception as e:
            self.logger.warning(f"FreeCAD open failed: {str(e)}")
            return False

    def update_parameters(self, py_file: str, parameters: Dict[str, float]) -> str:
        self.logger.info(f"Step 8: Updating {len(parameters)} parameters")

        try:
            for param_name, value in parameters.items():
                is_valid, error_msg = self.param_updater.validate_parameter_value(param_name, value)
                if not is_valid:
                    raise ParameterUpdateError(f"Invalid value for {param_name}: {error_msg or 'Invalid value'}")

            self.param_updater.update_python_file(py_file, parameters)
            self.logger.info("Parameters updated successfully")
            return py_file

        except Exception as e:
            self.logger.error(f"Parameter update failed: {str(e)}")
            raise ParameterUpdateError(f"Failed to update parameters: {str(e)}")

    def regenerate_from_updated_python(self, py_file: str, output_name: str, open_freecad: bool = False) -> str:
        self.logger.info("Step 9: Regenerating STEP from updated Python")

        py_path = Path(py_file)
        if not py_path.is_absolute():
            py_path = config.BASE_DIR / py_path

        content = py_path.read_text()
        import re as re_mod
        content = re_mod.sub(
            r"cq\.exporters\.export\(result,\s*['\"][\w.-]+\.step['\"]\)",
            f"cq.exporters.export(result, '{output_name}.step')",
            content,
        )
        py_path.write_text(content)

        step_file = self.execute_cadquery_code(str(py_path), output_name)

        if open_freecad:
            try:
                self.freecad.reload_step_file(step_file)
            except Exception as e:
                self.logger.warning(f"FreeCAD reload failed: {e}")

        return step_file

    def process_from_json(self, json_data: Dict, output_name: Optional[str] = None, open_freecad: bool = True,
                          prompt: Optional[str] = None) -> Dict[str, Any]:
        """Build a model from SCL JSON. With *prompt*, also compare it with that request."""
        try:
            # Remove any _comment keys the LLM may have injected (copied from schema examples)
            json_data = self._strip_llm_comments(json_data)
            json_data, repairs = repair_json(json_data)
            if repairs:
                self.logger.info(f"Auto-repaired input JSON: {repairs}")

            self.validate_json(json_data)

            if not output_name:
                output_name = json_data.get("final_name", "output")
                if not output_name or output_name.strip() == "":
                    output_name = "output"

            output_name = safe_name(output_name)

            json_file = config.JSON_OUTPUT_DIR / f"{output_name}.json"
            with open(json_file, "w") as f:
                json.dump(json_data, f, indent=2)
            self.logger.info(f"Saved JSON: {json_file}")

            py_file = self.generate_cadquery_code(json_data, output_name)

            report: Dict[str, Any] = {}
            step_file = self.execute_cadquery_code(py_file, output_name, report=report)

            if prompt is None:
                problems = report["ineffective"] + geometry_warnings(report["geometry"])
            else:
                problems = find_problems(prompt, step_file, report["geometry"], report["ineffective"])

            params_result = self.extract_parameters(py_file)

            if open_freecad:
                freecad_opened = self.open_in_freecad(step_file)
            else:
                freecad_opened = False

            return {
                "status": "success",
                "json_file": str(json_file),
                "py_file": py_file,
                "step_file": step_file,
                "parameters": params_result,
                "freecad_opened": freecad_opened,
                "geometry": report["geometry"],
                "warnings": report["warnings"] + problems,
                "problems": problems,
            }

        except SynthoCadError as e:
            self.logger.error(f"Pipeline failed: {e.message}")
            return {"status": "error", "error": e.to_dict()}
        except Exception as e:
            self.logger.error(f"Unexpected error: {str(e)}")
            return {"status": "error", "error": {"code": "UNKNOWN_ERROR", "message": str(e)}}

    def process_from_prompt(self, prompt: str, open_freecad: bool = True) -> Dict[str, Any]:
        """Generate a model, retrying with feedback until it is valid and matches the request.

        If no attempt matches completely, the closest one is returned with warnings.
        """
        try:
            self.validate_prompt(prompt)
        except SynthoCadError as e:
            return {"status": "error", "error": e.to_dict()}

        feedback = None
        last_error: Dict[str, Any] = {}
        best: Optional[Dict[str, Any]] = None  # closest attempt so far
        best_json: Dict[str, Any] = {}
        built_last = False  # whether the files on disk are the best attempt's
        for attempt in range(1, config.GENERATION_MAX_ATTEMPTS + 1):
            self.logger.info(f"Generation attempt {attempt}/{config.GENERATION_MAX_ATTEMPTS}")
            try:
                json_data = self.generate_json_from_prompt(prompt, feedback)
            except LLMUnavailableError as e:
                last_error = e.to_dict()
                break
            except JSONGenerationError as e:
                last_error = e.to_dict()
                feedback = e.message[-2000:]
                continue

            result = self.process_from_json(json_data, open_freecad=False, prompt=prompt)
            if result.get("status") == "success":
                result["generation_mode"] = "gemini"
                result["attempts"] = attempt
                improved = best is None or len(result["problems"]) < len(best["problems"])
                if improved:
                    best, best_json = result, json_data
                built_last = improved
                if not result["problems"]:
                    break
                self.logger.warning(f"Model does not match the request: {result['problems']}")
                feedback = (
                    "The JSON was valid, but the model does not match the request:\n- "
                    + "\n- ".join(result["problems"])
                    + "\nThe finished model spans " + ", ".join(
                        f"{axis} {low:g} to {high:g}"
                        for axis, (low, high) in zip("XYZ", result["geometry"]["range_mm"])
                    ) + ". Check the outline, position and direction of every part."
                    + f"\nPrevious JSON: {json.dumps(json_data)}"
                )
                continue

            built_last = False
            last_error = result["error"]
            feedback = (
                f"Error: {str(last_error.get('message', ''))[-2000:]}\n"
                f"Previous JSON: {json.dumps(json_data)}"
            )

        if best is not None:
            if not built_last:
                # A later, worse attempt may have overwritten files of the same name.
                attempts = best["attempts"]
                best = self.process_from_json(best_json, open_freecad=False, prompt=prompt)
                best.update(generation_mode="gemini", attempts=attempts)
            if open_freecad:
                best["freecad_opened"] = self.open_in_freecad(best["step_file"])
            return best

        fallback = _basic_shape_from_prompt(prompt)
        if fallback is not None:
            self.logger.warning(
                "Gemini generation failed; using the built-in basic shape generator for %s (%s)",
                fallback.get("final_shape", "shape"),
                last_error.get("message"),
            )
            result = self.process_from_json(fallback, open_freecad=open_freecad)
            if result.get("status") == "success":
                result["generation_mode"] = "basic_shape_fallback"
                result["final_shape"] = fallback.get("final_shape")
                result["warnings"].insert(
                    0, f"Built locally without AI. {last_error.get('message', '')}".strip()
                )
            return result

        return {"status": "error", "error": last_error}


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python main.py <json_file>")
        sys.exit(1)

    json_file_path = sys.argv[1]

    with open(json_file_path, "r") as f:
        json_data = json.load(f)

    pipeline = SynthoCadPipeline()
    result = pipeline.process_from_json(json_data, open_freecad=False)

    if result["status"] == "success":
        print("[SUCCESS]")
        print(f"  JSON:       {result['json_file']}")
        print(f"  Python:     {result['py_file']}")
        print(f"  STEP:       {result['step_file']}")
        print(f"  Parameters: {result['parameters']['total_count']} found")
    else:
        print(f"[FAILED] {result['error']}")
        sys.exit(1)
