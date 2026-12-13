import cadquery as cq
import math

# --- part_1: Main_Plate_Disk ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(100.0)
wp = wp.extrude(15.0)
result = wp

# --- part_2: Center_Hub ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 15.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(25.0)
wp = wp.extrude(10.0)
result = result.union(wp)

# --- part_3: Center_Bore ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(12.5)
wp = wp.extrude(25.0)
result = result.cut(wp)

# --- part_4: Inner_Ring_Holes ---
wp = cq.Workplane('XY').transformed(
    offset=(50.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(3.0).extrude(12.0)
pattern_original = wp
for i in range(1, 12):
    angle = 30.0 * i
    wp = wp.union(pattern_original.rotate((0.0, 0.0, 0.0), (0.0, 0.0, 1.0), angle))
result = result.cut(wp)

# --- part_5: Middle_Ring_Holes ---
wp = cq.Workplane('XY').transformed(
    offset=(70.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(2.5).extrude(12.0)
pattern_original = wp
for i in range(1, 24):
    angle = 15.0 * i
    wp = wp.union(pattern_original.rotate((0.0, 0.0, 0.0), (0.0, 0.0, 1.0), angle))
result = result.cut(wp)

# --- part_6: Outer_Ring_Holes ---
wp = cq.Workplane('XY').transformed(
    offset=(90.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(2.0).extrude(12.0)
pattern_original = wp
for i in range(1, 36):
    angle = 10.0 * i
    wp = wp.union(pattern_original.rotate((0.0, 0.0, 0.0), (0.0, 0.0, 1.0), angle))
result = result.cut(wp)

# --- part_7: Keyway_Slot ---
wp = cq.Workplane('XY').transformed(
    offset=(8.5, -4.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0)
wp = wp.lineTo(8.0, 0.0)
wp = wp.lineTo(8.0, 4.0)
wp = wp.lineTo(0.0, 4.0)
wp = wp.lineTo(0.0, 0.0)
wp = wp.close()
wp = wp.extrude(25.0)
result = result.cut(wp)

cq.exporters.export(result, 'indexing_plate.step')