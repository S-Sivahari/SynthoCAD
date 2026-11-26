import cadquery as cq
import math

# --- part_1: Valve_Disc ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(21.0)
wp = wp.extrude(4.5)
result = wp

# --- part_2: Actuation_Arm ---
wp = cq.Workplane('XY').transformed(
    offset=(21.0, -5.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(-15.0, -5.0)
wp = wp.lineTo(15.0, -5.0)
wp = wp.lineTo(15.0, 5.0)
wp = wp.lineTo(-15.0, 5.0)
wp = wp.lineTo(-15.0, -5.0)
wp = wp.close()
wp = wp.extrude(4.5)
result = result.union(wp)

cq.exporters.export(result, 'wastegate_flapper.step')