import cadquery as cq
import math

# --- part_1: Box Section Beam ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(-30.0, -40.0)
wp = wp.lineTo(30.0, -40.0)
wp = wp.lineTo(30.0, 40.0)
wp = wp.lineTo(-30.0, 40.0)
wp = wp.lineTo(-30.0, -40.0)
wp = wp.close()
wp = wp.moveTo(-27.5, -37.5)
wp = wp.lineTo(27.5, -37.5)
wp = wp.lineTo(27.5, 37.5)
wp = wp.lineTo(-27.5, 37.5)
wp = wp.lineTo(-27.5, -37.5)
wp = wp.close()
wp = wp.extrude(1200.0)
result = wp

# --- part_2: Left Mounting Bracket ---
wp = cq.Workplane('XY').transformed(
    offset=(60.0, 0.0, 150.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(-40.0, -30.0)
wp = wp.lineTo(40.0, -30.0)
wp = wp.lineTo(40.0, 30.0)
wp = wp.lineTo(-40.0, 30.0)
wp = wp.lineTo(-40.0, -30.0)
wp = wp.close()
wp = wp.extrude(8.0)
result = result.union(wp)

# --- part_3: Right Mounting Bracket ---
wp = cq.Workplane('XY').transformed(
    offset=(60.0, 0.0, 970.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(-40.0, -30.0)
wp = wp.lineTo(40.0, -30.0)
wp = wp.lineTo(40.0, 30.0)
wp = wp.lineTo(-40.0, 30.0)
wp = wp.lineTo(-40.0, -30.0)
wp = wp.close()
wp = wp.extrude(8.0)
result = result.union(wp)

cq.exporters.export(result, 'bumper_beam_steel.step')