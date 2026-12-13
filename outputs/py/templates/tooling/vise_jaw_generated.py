import cadquery as cq
import math

# --- part_1: Jaw_Block_Body ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0)
wp = wp.lineTo(100.0, 0.0)
wp = wp.lineTo(100.0, 30.0)
wp = wp.lineTo(0.0, 30.0)
wp = wp.lineTo(0.0, 0.0)
wp = wp.close()
wp = wp.extrude(25.0)
result = wp

# --- part_2: V_Groove_Top_Cut ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 15.0, 17.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0)
wp = wp.lineTo(100.0, 0.0)
wp = wp.lineTo(100.0, 8.0)
wp = wp.lineTo(0.0, 8.0)
wp = wp.lineTo(0.0, 0.0)
wp = wp.close()
wp = wp.extrude(8.0)
result = result.cut(wp)

# --- part_3: Step_Cut ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 12.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0)
wp = wp.lineTo(100.0, 0.0)
wp = wp.lineTo(100.0, 10.0)
wp = wp.lineTo(0.0, 10.0)
wp = wp.lineTo(0.0, 0.0)
wp = wp.close()
wp = wp.extrude(13.0)
result = result.cut(wp)

# --- part_4: Face_Serrations ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 20.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(5.0, 0.0)
wp = wp.lineTo(5.5, 0.0)
wp = wp.lineTo(5.5, 0.5)
wp = wp.lineTo(5.0, 0.5)
wp = wp.lineTo(5.0, 0.0)
wp = wp.close()
wp = wp.extrude(12.0)
pattern_original = wp
for i in range(1, 10):
    offset = (1.0*9.0*i, 0.0*9.0*i, 0.0*9.0*i)
    wp = wp.union(pattern_original.translate(offset))
result = result.cut(wp)

# --- part_5: Mounting_Bolt_Holes ---
wp = cq.Workplane('XY').transformed(
    offset=(20.0, 15.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(4.0).extrude(25.0)
pattern_original = wp
for i in range(1, 2):
    offset = (1.0*60.0*i, 0.0*60.0*i, 0.0*60.0*i)
    wp = wp.union(pattern_original.translate(offset))
result = result.cut(wp)

cq.exporters.export(result, 'vise_jaw.step')