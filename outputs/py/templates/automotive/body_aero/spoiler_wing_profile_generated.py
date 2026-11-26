import cadquery as cq
import math

# --- part_1: Wing Profile Body ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(17.5)
wp = wp.extrude(1200.0)
result = wp

# --- part_2: Left End Cap ---
wp = cq.Workplane('XY').transformed(
    offset=(-8.0, -8.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(-25.5, -25.5)
wp = wp.lineTo(25.5, -25.5)
wp = wp.lineTo(25.5, 25.5)
wp = wp.lineTo(-25.5, 25.5)
wp = wp.lineTo(-25.5, -25.5)
wp = wp.close()
wp = wp.extrude(8.0)
result = result.union(wp)

# --- part_3: Right End Cap ---
wp = cq.Workplane('XY').transformed(
    offset=(-8.0, -8.0, 1200.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(-25.5, -25.5)
wp = wp.lineTo(25.5, -25.5)
wp = wp.lineTo(25.5, 25.5)
wp = wp.lineTo(-25.5, 25.5)
wp = wp.lineTo(-25.5, -25.5)
wp = wp.close()
wp = wp.extrude(8.0)
result = result.union(wp)

# --- part_4: Left Stanchion ---
wp = cq.Workplane('XY').transformed(
    offset=(17.5, 0.0, 200.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(10.0)
wp = wp.extrude(80.0)
result = result.union(wp)

# --- part_5: Right Stanchion ---
wp = cq.Workplane('XY').transformed(
    offset=(17.5, 0.0, 1000.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(10.0)
wp = wp.extrude(80.0)
result = result.union(wp)

cq.exporters.export(result, 'spoiler_wing_profile.step')