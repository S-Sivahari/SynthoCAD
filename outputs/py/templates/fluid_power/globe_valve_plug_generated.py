import cadquery as cq
import math

# --- part_1: Conical Plug Body ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(12.0)
wp = wp.extrude(35.0)
result = wp

# --- part_2: Stem Bore ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 15.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(6.0)
wp = wp.extrude(20.0)
result = result.cut(wp)

cq.exporters.export(result, 'globe_valve_plug.step')