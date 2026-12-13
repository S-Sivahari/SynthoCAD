import cadquery as cq
import math

# --- part_1: Front Guide Rail ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0)
wp = wp.lineTo(18.0, 0.0)
wp = wp.lineTo(18.0, 12.0)
wp = wp.lineTo(12.0, 12.0)
wp = wp.lineTo(12.0, 3.0)
wp = wp.lineTo(6.0, 3.0)
wp = wp.lineTo(6.0, 12.0)
wp = wp.lineTo(0.0, 12.0)
wp = wp.lineTo(0.0, 0.0)
wp = wp.close()
wp = wp.extrude(450.0)
result = wp

# --- part_2: Rear Guide Rail ---
wp = cq.Workplane('XY').transformed(
    offset=(150.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0)
wp = wp.lineTo(18.0, 0.0)
wp = wp.lineTo(18.0, 12.0)
wp = wp.lineTo(12.0, 12.0)
wp = wp.lineTo(12.0, 3.0)
wp = wp.lineTo(6.0, 3.0)
wp = wp.lineTo(6.0, 12.0)
wp = wp.lineTo(0.0, 12.0)
wp = wp.lineTo(0.0, 0.0)
wp = wp.close()
wp = wp.extrude(450.0)
result = result.union(wp)

# --- part_3: Cable Drum Housing Boss ---
wp = cq.Workplane('XY').transformed(
    offset=(84.0, 6.0, -35.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(30.0)
wp = wp.extrude(20.0)
result = result.union(wp)

# --- part_4: Drum Shaft Bore ---
wp = cq.Workplane('XY').transformed(
    offset=(84.0, 6.0, -35.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(10.0)
wp = wp.extrude(20.0)
result = result.cut(wp)

cq.exporters.export(result, 'window_regulator_track.step')