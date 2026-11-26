import cadquery as cq
import math

# --- part_1: Carrier_Main_Disc ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(60.0)
wp = wp.moveTo(0.0, 0.0).circle(12.5)
wp = wp.extrude(12.0)
result = wp

# --- part_2: Planet_Pin_Bore_1 ---
wp = cq.Workplane('XY').transformed(
    offset=(37.5, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(8.0)
wp = wp.extrude(12.0)
result = result.cut(wp)

cq.exporters.export(result, 'planetary_planet_carrier.step')