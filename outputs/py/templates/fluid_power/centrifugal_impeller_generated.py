import cadquery as cq
import math

# --- part_1: Back_Plate_Disk ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(75.0)
wp = wp.extrude(4.0)
result = wp

# --- part_2: Hub_Boss ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 4.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(25.0)
wp = wp.extrude(25.0)
result = result.union(wp)

# --- part_3: Radial_Vanes ---
wp = cq.Workplane('XY').transformed(
    offset=(25.0, -2.0, 4.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0)
wp = wp.lineTo(50.0, 0.0)
wp = wp.lineTo(50.0, 4.0)
wp = wp.lineTo(0.0, 4.0)
wp = wp.lineTo(0.0, 0.0)
wp = wp.close()
wp = wp.extrude(18.0)
pattern_original = wp
for i in range(1, 6):
    angle = 60.0 * i
    wp = wp.union(pattern_original.rotate((0.0, 0.0, 0.0), (0.0, 0.0, 1.0), angle))
result = result.union(wp)

# --- part_4: Front_Shroud ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 22.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(75.0)
wp = wp.extrude(4.0)
result = result.union(wp)

# --- part_5: Eye_Opening ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 22.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(20.0)
wp = wp.extrude(4.0)
result = result.cut(wp)

# --- part_6: Shaft_Bore ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(10.0)
wp = wp.extrude(29.0)
result = result.cut(wp)

# --- part_7: Keyway ---
wp = cq.Workplane('XY').transformed(
    offset=(7.0, -3.0, 4.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0)
wp = wp.lineTo(6.0, 0.0)
wp = wp.lineTo(6.0, 3.0)
wp = wp.lineTo(0.0, 3.0)
wp = wp.lineTo(0.0, 0.0)
wp = wp.close()
wp = wp.extrude(25.0)
result = result.cut(wp)

cq.exporters.export(result, 'centrifugal_impeller.step')