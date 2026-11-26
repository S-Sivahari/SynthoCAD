import cadquery as cq
import math

# --- part_1: Outer Skin Panel ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(-600.0, -450.0)
wp = wp.lineTo(600.0, -450.0)
wp = wp.lineTo(600.0, 450.0)
wp = wp.lineTo(-600.0, 450.0)
wp = wp.lineTo(-600.0, -450.0)
wp = wp.close()
wp = wp.extrude(0.75)
result = wp

# --- part_2: Front Hem Flange ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, -15.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(-600.0, -7.5)
wp = wp.lineTo(600.0, -7.5)
wp = wp.lineTo(600.0, 7.5)
wp = wp.lineTo(-600.0, 7.5)
wp = wp.lineTo(-600.0, -7.5)
wp = wp.close()
wp = wp.extrude(8.0)
result = result.union(wp)

# --- part_3: Rear Hem Flange ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 900.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(-600.0, -7.5)
wp = wp.lineTo(600.0, -7.5)
wp = wp.lineTo(600.0, 7.5)
wp = wp.lineTo(-600.0, 7.5)
wp = wp.lineTo(-600.0, -7.5)
wp = wp.close()
wp = wp.extrude(8.0)
result = result.union(wp)

# --- part_4: Left Hem Flange ---
wp = cq.Workplane('XY').transformed(
    offset=(-15.0, 0.0, 0.0),
    rotate=(0.0, 90.0, 0.0)
)
wp = wp.moveTo(-465.0, -7.5)
wp = wp.lineTo(465.0, -7.5)
wp = wp.lineTo(465.0, 7.5)
wp = wp.lineTo(-465.0, 7.5)
wp = wp.lineTo(-465.0, -7.5)
wp = wp.close()
wp = wp.extrude(8.0)
result = result.union(wp)

# --- part_5: Right Hem Flange ---
wp = cq.Workplane('XY').transformed(
    offset=(1200.0, 0.0, 0.0),
    rotate=(0.0, 90.0, 0.0)
)
wp = wp.moveTo(-465.0, -7.5)
wp = wp.lineTo(465.0, -7.5)
wp = wp.lineTo(465.0, 7.5)
wp = wp.lineTo(-465.0, 7.5)
wp = wp.lineTo(-465.0, -7.5)
wp = wp.close()
wp = wp.extrude(8.0)
result = result.union(wp)

cq.exporters.export(result, 'trunk_lid_skin.step')