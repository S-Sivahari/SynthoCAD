import cadquery as cq
import math

# --- part_1: Carrier_Disc ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(74.0)
wp = wp.moveTo(0.0, 0.0).circle(15.0)
wp = wp.extrude(14.0)
result = wp

# --- part_2: Pinion_Pin_Bore_1 ---
wp = cq.Workplane('XY').transformed(
    offset=(49.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(10.0)
wp = wp.extrude(14.0)
result = result.cut(wp)

# --- part_3: Pinion_Pin_Bore_2 ---
wp = cq.Workplane('XY').transformed(
    offset=(-49.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(10.0)
wp = wp.extrude(14.0)
result = result.cut(wp)

# --- part_4: Pinion_Pin_Bore_3 ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 49.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(10.0)
wp = wp.extrude(14.0)
result = result.cut(wp)

# --- part_5: Pinion_Pin_Bore_4 ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, -49.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(10.0)
wp = wp.extrude(14.0)
result = result.cut(wp)

cq.exporters.export(result, 'planetary_carrier_disc.step')