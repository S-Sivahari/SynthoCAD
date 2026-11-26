import cadquery as cq
import math

# --- part_1: Piston_Body ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(43.0)
wp = wp.extrude(52.0)
result = wp

# --- part_2: Ring_Groove_1_Top_Compression ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 46.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(43.0)
wp = wp.moveTo(0.0, 0.0).circle(39.5)
wp = wp.extrude(1.5)
result = result.cut(wp)

# --- part_3: Ring_Groove_2_Second_Compression ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 41.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(43.0)
wp = wp.moveTo(0.0, 0.0).circle(39.5)
wp = wp.extrude(1.5)
result = result.cut(wp)

# --- part_4: Ring_Groove_3_Oil_Control ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 35.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(43.0)
wp = wp.moveTo(0.0, 0.0).circle(38.5)
wp = wp.extrude(3.0)
result = result.cut(wp)

# --- part_5: Wrist_Pin_Bore ---
wp = cq.Workplane('XY').transformed(
    offset=(0.5, 0.0, 20.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(11.0)
wp = wp.extrude(62.0)
result = result.cut(wp)

# --- part_6: Interior_Bowl_Cavity ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 8.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(36.0)
wp = wp.extrude(38.0)
result = result.cut(wp)

cq.exporters.export(result, 'piston.step')