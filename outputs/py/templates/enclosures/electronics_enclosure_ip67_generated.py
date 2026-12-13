import cadquery as cq
import math

# --- part_1: Enclosure_Outer_Box ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0)
wp = wp.lineTo(200.0, 0.0)
wp = wp.lineTo(200.0, 150.0)
wp = wp.lineTo(0.0, 150.0)
wp = wp.lineTo(0.0, 0.0)
wp = wp.close()
wp = wp.extrude(75.0)
result = wp

# --- part_2: Internal_Cavity ---
wp = cq.Workplane('XY').transformed(
    offset=(4.0, 4.0, 4.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0)
wp = wp.lineTo(192.0, 0.0)
wp = wp.lineTo(192.0, 142.0)
wp = wp.lineTo(0.0, 142.0)
wp = wp.lineTo(0.0, 0.0)
wp = wp.close()
wp = wp.extrude(71.0)
result = result.cut(wp)

# --- part_3: PCB_Standoffs_Front ---
wp = cq.Workplane('XY').transformed(
    offset=(15.0, 15.0, 4.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(4.0)
wp = wp.extrude(10.0)
pattern_original = wp
for i in range(1, 2):
    offset = (1.0*170.0*i, 0.0*170.0*i, 0.0*170.0*i)
    wp = wp.union(pattern_original.translate(offset))
result = result.union(wp)

# --- part_4: PCB_Standoffs_Rear ---
wp = cq.Workplane('XY').transformed(
    offset=(15.0, 135.0, 4.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(4.0)
wp = wp.extrude(10.0)
pattern_original = wp
for i in range(1, 2):
    offset = (1.0*170.0*i, 0.0*170.0*i, 0.0*170.0*i)
    wp = wp.union(pattern_original.translate(offset))
result = result.union(wp)

# --- part_5: PCB_Mount_Holes_Front ---
wp = cq.Workplane('XY').transformed(
    offset=(15.0, 15.0, 4.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(1.75).extrude(10.0)
pattern_original = wp
for i in range(1, 2):
    offset = (1.0*170.0*i, 0.0*170.0*i, 0.0*170.0*i)
    wp = wp.union(pattern_original.translate(offset))
result = result.cut(wp)

# --- part_6: PCB_Mount_Holes_Rear ---
wp = cq.Workplane('XY').transformed(
    offset=(15.0, 135.0, 4.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(1.75).extrude(10.0)
pattern_original = wp
for i in range(1, 2):
    offset = (1.0*170.0*i, 0.0*170.0*i, 0.0*170.0*i)
    wp = wp.union(pattern_original.translate(offset))
result = result.cut(wp)

# --- part_7: Cable_Gland_Holes ---
wp = cq.Workplane('XY').transformed(
    offset=(50.0, 0.0, 35.0),
    rotate=(-90.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(10.0).extrude(4.0)
pattern_original = wp
for i in range(1, 2):
    offset = (1.0*100.0*i, 0.0*100.0*i, 0.0*100.0*i)
    wp = wp.union(pattern_original.translate(offset))
result = result.cut(wp)

cq.exporters.export(result, 'electronics_enclosure_ip67.step')