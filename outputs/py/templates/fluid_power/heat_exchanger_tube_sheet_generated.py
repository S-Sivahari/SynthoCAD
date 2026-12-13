import cadquery as cq
import math

# --- part_1: Tube_Sheet_Plate ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(100.0)
wp = wp.extrude(20.0)
result = wp

# --- part_2: Tube_Holes_Ring_1 ---
wp = cq.Workplane('XY').transformed(
    offset=(25.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(6.0).extrude(20.0)
pattern_original = wp
for i in range(1, 6):
    angle = 60.0 * i
    wp = wp.union(pattern_original.rotate((0.0, 0.0, 0.0), (0.0, 0.0, 1.0), angle))
result = result.cut(wp)

# --- part_3: Tube_Holes_Ring_2 ---
wp = cq.Workplane('XY').transformed(
    offset=(45.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(6.0).extrude(20.0)
pattern_original = wp
for i in range(1, 12):
    angle = 30.0 * i
    wp = wp.union(pattern_original.rotate((0.0, 0.0, 0.0), (0.0, 0.0, 1.0), angle))
result = result.cut(wp)

# --- part_4: Tube_Holes_Ring_3 ---
wp = cq.Workplane('XY').transformed(
    offset=(65.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(6.0).extrude(20.0)
pattern_original = wp
for i in range(1, 18):
    angle = 20.0 * i
    wp = wp.union(pattern_original.rotate((0.0, 0.0, 0.0), (0.0, 0.0, 1.0), angle))
result = result.cut(wp)

# --- part_5: Bolt_Holes ---
wp = cq.Workplane('XY').transformed(
    offset=(95.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(7.0).extrude(20.0)
pattern_original = wp
for i in range(1, 12):
    angle = 30.0 * i
    wp = wp.union(pattern_original.rotate((0.0, 0.0, 0.0), (0.0, 0.0, 1.0), angle))
result = result.cut(wp)

# --- part_6: Gasket_Groove ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(92.5)
wp = wp.moveTo(0.0, 0.0).circle(87.5)
wp = wp.extrude(2.0)
result = result.cut(wp)

cq.exporters.export(result, 'heat_exchanger_tube_sheet.step')