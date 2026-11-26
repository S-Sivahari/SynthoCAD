import cadquery as cq
import math

# --- part_1: LH_Helical_Gear ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(27.5)
wp = wp.moveTo(0.0, 0.0).circle(10.0)
wp = wp.extrude(30.0)
result = wp

cq.exporters.export(result, 'helical_gear_lh.step')