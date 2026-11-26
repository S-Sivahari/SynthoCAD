"""Verify that an exported STEP file contains real, usable geometry."""
from typing import Any, Dict

import cadquery as cq

MIN_VOLUME_MM3 = 1e-6


class GeometryError(ValueError):
    """The STEP file exists but does not describe a usable solid."""


def check_step(step_path: str) -> Dict[str, Any]:
    """Return solid count, volume and bounding box, or raise GeometryError."""
    try:
        solids = cq.importers.importStep(str(step_path)).solids().vals()
    except Exception as exc:
        raise GeometryError(f"The STEP file could not be read back: {exc}") from exc

    if not solids:
        raise GeometryError(
            "The result contains no solid body. Check that profiles are closed, "
            "dimensions are non-zero, and cuts do not remove the whole part."
        )
    if not all(solid.isValid() for solid in solids):
        raise GeometryError("The result contains an invalid (self-intersecting or open) solid.")

    volume = sum(solid.Volume() for solid in solids)
    if volume <= MIN_VOLUME_MM3:
        raise GeometryError("The result has no volume.")

    boxes = [solid.BoundingBox() for solid in solids]
    bbox = [
        max(getattr(b, f"{axis}max") for b in boxes) - min(getattr(b, f"{axis}min") for b in boxes)
        for axis in "xyz"
    ]
    return {
        "solids": len(solids),
        "volume_mm3": round(volume, 3),
        "bbox_mm": [round(v, 3) for v in bbox],
    }


def geometry_warnings(geometry: Dict[str, Any]) -> list:
    if geometry["solids"] > 1:
        return [
            f"The model consists of {geometry['solids']} separate solids; "
            "some features may not be connected."
        ]
    return []
