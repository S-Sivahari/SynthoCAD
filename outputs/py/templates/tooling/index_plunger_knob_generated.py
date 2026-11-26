import cadquery as cq
import math

# --- part_1: Barrel Body ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(10.0)
wp = wp.extrude(40.0)
result = wp

# --- part_2: Knurled Knob ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 40.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(15.0)
wp = wp.extrude(22.0)
result = result.union(wp)

# --- part_3: Nose Pin ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, -20.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(4.0)
wp = wp.extrude(20.0)
result = result.union(wp)

cq.exporters.export(result, 'index_plunger_knob.step')