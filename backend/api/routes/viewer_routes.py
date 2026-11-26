from flask import Blueprint, request, jsonify
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parent.parent.parent))

from services.freecad_instance_generator import FreeCADInstanceGenerator
from utils.logger import api_logger
from utils.errors import SynthoCadError
from utils.security import resolve_within
from core import config


bp = Blueprint('viewer', __name__)


def _resolve_step_path(step_file: str):
    """Accept only STEP files inside the output or upload folders."""
    candidate = Path(step_file)
    if not candidate.is_absolute():
        candidate = config.STEP_OUTPUT_DIR / candidate
    if candidate.suffix.lower() not in ('.step', '.stp'):
        return None
    candidate = candidate.resolve()
    for base in (config.STEP_OUTPUT_DIR, config.UPLOAD_DIR, config.DATA_DIR / 'uploads'):
        if base.resolve() in candidate.parents:
            return resolve_within(base, str(candidate.relative_to(base.resolve())))
    return None


@bp.route('/open', methods=['POST'])
def open_in_freecad():
    """
    Open a STEP file in FreeCAD GUI.
    
    Request Body:
    {
        "step_file": "output.step"   (inside the output or upload folders)
    }
    
    Returns:
    {
        "status": "success",
        "message": "STEP file opened in FreeCAD",
        "step_file": "/path/to/file.step"
    }
    """
    try:
        data = request.get_json()
        step_file = data.get('step_file', '')
        
        if not step_file:
            return jsonify({
                'status': 'error',
                'error': 'step_file is required'
            }), 400
        
        step_path = _resolve_step_path(step_file)
        if step_path is None or not step_path.exists():
            return jsonify({
                'status': 'error',
                'error': f'STEP file not found: {step_file}'
            }), 404
        
        api_logger.info(f"Opening STEP file in FreeCAD: {step_path}")
        
        freecad_instance = FreeCADInstanceGenerator()
        freecad_instance.open_step_file(str(step_path), async_mode=True)
        
        api_logger.info("STEP file opened successfully in FreeCAD")
        
        return jsonify({
            'status': 'success',
            'message': 'STEP file opened in FreeCAD',
            'step_file': str(step_path)
        }), 200
        
    except FileNotFoundError as e:
        api_logger.error(f"File not found: {str(e)}")
        return jsonify({
            'status': 'error',
            'error': str(e)
        }), 404
        
    except RuntimeError as e:
        api_logger.error(f"FreeCAD runtime error: {str(e)}")
        return jsonify({
            'status': 'error',
            'error': str(e),
            'hint': 'Make sure FreeCAD is installed or set FREECAD_PATH in .env'
        }), 500
        
    except Exception as e:
        api_logger.error(f"Unexpected error opening FreeCAD: {str(e)}")
        return jsonify({
            'status': 'error',
            'error': f'Failed to open FreeCAD: {str(e)}'
        }), 500


@bp.route('/reload', methods=['POST'])
def reload_in_freecad():
    """
    Reload a STEP file in FreeCAD (closes and reopens).
    
    Request Body:
    {
        "step_file": "output.step"
    }
    """
    try:
        data = request.get_json()
        step_file = data.get('step_file', '')
        
        if not step_file:
            return jsonify({
                'status': 'error',
                'error': 'step_file is required'
            }), 400
        
        step_path = _resolve_step_path(step_file)
        if step_path is None or not step_path.exists():
            return jsonify({
                'status': 'error',
                'error': f'STEP file not found: {step_file}'
            }), 404
        
        api_logger.info(f"Reloading STEP file in FreeCAD: {step_path}")
        
        freecad_instance = FreeCADInstanceGenerator()
        freecad_instance.reload_step_file(str(step_path))
        
        api_logger.info("STEP file reloaded successfully in FreeCAD")
        
        return jsonify({
            'status': 'success',
            'message': 'STEP file reloaded in FreeCAD',
            'step_file': str(step_path)
        }), 200
        
    except FileNotFoundError as e:
        api_logger.error(f"File not found: {str(e)}")
        return jsonify({
            'status': 'error',
            'error': str(e)
        }), 404
        
    except RuntimeError as e:
        api_logger.error(f"FreeCAD runtime error: {str(e)}")
        return jsonify({
            'status': 'error',
            'error': str(e)
        }), 500
        
    except Exception as e:
        api_logger.error(f"Unexpected error reloading FreeCAD: {str(e)}")
        return jsonify({
            'status': 'error',
            'error': f'Failed to reload FreeCAD: {str(e)}'
        }), 500


@bp.route('/check', methods=['GET'])
def check_freecad():
    """
    Check if FreeCAD is installed and return its path.
    
    Returns:
    {
        "installed": true/false,
        "path": "/path/to/freecad.exe" or null
    }
    """
    try:
        freecad_instance = FreeCADInstanceGenerator()
        
        return jsonify({
            'installed': freecad_instance.freecad_path is not None,
            'path': freecad_instance.freecad_path
        }), 200
        
    except Exception as e:
        api_logger.error(f"Error checking FreeCAD: {str(e)}")
        return jsonify({
            'installed': False,
            'path': None,
            'error': str(e)
        }), 200
