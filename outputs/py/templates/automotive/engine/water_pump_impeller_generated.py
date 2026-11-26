import cadquery as cq
import math

# --- part_1: Impeller_Disc ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(45.0)
wp = wp.moveTo(0.0, 0.0).circle(12.0)
wp = wp.extrude(5.0)
result = wp

# --- part_2: Impeller_Blade ---
wp = cq.Workplane('XY').transformed(
    offset=(12.0, -3.0, 5.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0)
wp = wp.lineTo(30.0, 0.0)
wp = wp.lineTo(30.0, 6.0)
wp = wp.lineTo(0.0, 6.0)
wp = wp.lineTo(0.0, 0.0)
wp = wp.close()
wp = wp.extrude(12.0)
result = result.union(wp)

# --- part_3: Shaft_Hub ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, -14.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(12.0)
wp = wp.moveTo(0.0, 0.0).circle(7.0)
wp = wp.extrude(14.0)
result = result.union(wp)

cq.exporters.export(result, 'water_pump_impeller.step')