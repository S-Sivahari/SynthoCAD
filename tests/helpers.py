"""Small builders for SCL JSON and test solids."""
import math

import cadquery as cq

from core import config
from core.geometry_check import check_step

PI = math.pi


def line(start, end):
    return {"Start Point": list(start), "End Point": list(end)}


def polygon(points):
    return {
        f"line_{i + 1}": line(point, points[(i + 1) % len(points)])
        for i, point in enumerate(points)
    }


def part(**geometry):
    return {
        "coordinate_system": {"Euler Angles": [0, 0, 0], "Translation Vector": [0, 0, 0]},
        "description": {"name": "Part", "shape": "Part", "length": 1, "width": 1, "height": 1},
        **geometry,
    }


def model(name, *parts):
    return {
        "final_name": name, "final_shape": "Part", "units": "mm",
        "parts": {f"part_{i + 1}": p for i, p in enumerate(parts)},
    }


def box_part(length, width, height, operation="NewBodyFeatureOperation", scale=1):
    return part(
        sketch={"face_1": {"loop_1": polygon([(0, 0), (length, 0), (length, width), (0, width)])}},
        extrusion={
            "extrude_depth_towards_normal": height, "extrude_depth_opposite_normal": 0,
            "sketch_scale": scale, "operation": operation,
        },
    )


def box_model(name="Box", length=30, width=20, height=10):
    return model(name, box_part(length, width, height))


def revolve_model(profile, axis=(0, 0, 1), origin=(0, 0, 0)):
    return model("Revolved", part(
        revolve_profile={"face_1": {"loop_1": polygon(profile)}},
        revolve={
            "axis": list(axis), "angle": 360, "origin": list(origin),
            "operation": "NewBodyFeatureOperation",
        },
    ))


def plate_with_hole():
    """60 x 40 x 10 mm plate with a 10 mm through hole in the middle."""
    box = cq.Workplane("XY").box(60, 40, 10, centered=False)
    return box.faces(">Z").workplane(centerOption="CenterOfBoundBox").hole(10)


def save_step(solid, name="input") -> str:
    path = str(config.STEP_OUTPUT_DIR / f"{name}.step")
    cq.exporters.export(solid, path)
    return path


def assert_geometry(step_path, volume, bbox):
    geometry = check_step(step_path)
    assert geometry["volume_mm3"] == pytest_approx(volume), geometry
    assert geometry["bbox_mm"] == pytest_approx(list(bbox), abs=0.02), geometry


def pytest_approx(value, abs=1.0):
    import pytest

    return pytest.approx(value, abs=abs)
