import cadquery as cq
import math

# --- part_1: Rail_Body ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(8.0)
wp = wp.extrude(280.0)
result = wp

# --- part_2: Detent_Groove_1 ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 80.0),
    rotate=(90.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(2.5)
wp = wp.extrude(8.5)
result = result.cut(wp)

# --- part_3: Fork_Pin_Hole ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 140.0),
    rotate=(90.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(4.0)
wp = wp.extrude(16.0)
result = result.cut(wp)

cq.exporters.export(result, 'gear_selector_shaft.step')