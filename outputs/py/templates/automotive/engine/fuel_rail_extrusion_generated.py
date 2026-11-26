import cadquery as cq
import math

# --- part_1: Rail_Tube ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(9.0)
wp = wp.moveTo(0.0, 0.0).circle(6.0)
wp = wp.extrude(350.0)
result = wp

# --- part_2: Injector_Boss_1 ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 9.0, 46.0),
    rotate=(90.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(10.0)
wp = wp.moveTo(0.0, 0.0).circle(6.0)
wp = wp.extrude(15.0)
result = result.union(wp)

cq.exporters.export(result, 'fuel_rail_extrusion.step')