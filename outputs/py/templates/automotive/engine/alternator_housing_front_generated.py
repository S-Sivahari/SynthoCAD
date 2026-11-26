import cadquery as cq
import math

# --- part_1: Housing Disc ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(60.0)
wp = wp.extrude(30.0)
result = wp

# --- part_2: Bearing Bore ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(21.0)
wp = wp.extrude(30.0)
result = result.cut(wp)

# --- part_3: Mounting Ear ---
wp = cq.Workplane('XY').transformed(
    offset=(60.0, -10.0, 8.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(-10.0, -7.5)
wp = wp.lineTo(10.0, -7.5)
wp = wp.lineTo(10.0, 7.5)
wp = wp.lineTo(-10.0, 7.5)
wp = wp.lineTo(-10.0, -7.5)
wp = wp.close()
wp = wp.extrude(14.0)
result = result.union(wp)

cq.exporters.export(result, 'alternator_housing_front.step')