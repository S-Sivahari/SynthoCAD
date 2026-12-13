import cadquery as cq
import math

# --- part_1: Eye_Ring_Body ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, -8.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(17.5)
wp = wp.extrude(16.0)
result = wp

# --- part_2: Bearing_Bore ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, -8.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(6.0)
wp = wp.extrude(16.0)
result = result.cut(wp)

# --- part_3: Body_Transition ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, -15.0, 0.0),
    rotate=(90.0, 0.0, 0.0)
)
wp = wp.moveTo(-7.0, -8.5)
wp = wp.lineTo(7.0, -8.5)
wp = wp.lineTo(7.0, 8.5)
wp = wp.lineTo(-7.0, 8.5)
wp = wp.lineTo(-7.0, -8.5)
wp = wp.close()
wp = wp.extrude(12.5)
result = result.union(wp)

# --- part_4: Threaded_Shank ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, -27.5, 0.0),
    rotate=(90.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(6.0)
wp = wp.extrude(50.0)
result = result.union(wp)

# --- part_5: Wrench_Flats ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, -27.5, 0.0),
    rotate=(90.0, 0.0, 0.0)
)
wp = wp.moveTo(-8.5, -7.0)
wp = wp.lineTo(8.5, -7.0)
wp = wp.lineTo(8.5, 7.0)
wp = wp.lineTo(-8.5, 7.0)
wp = wp.lineTo(-8.5, -7.0)
wp = wp.close()
wp = wp.extrude(10.0)
result = result.union(wp)

# --- part_6: Grease_Nipple_Hole ---
wp = cq.Workplane('XY').transformed(
    offset=(17.5, 0.0, 0.0),
    rotate=(0.0, -90.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(2.0).extrude(12.0)
result = result.cut(wp)

cq.exporters.export(result, 'rod_end_bearing_housing.step')