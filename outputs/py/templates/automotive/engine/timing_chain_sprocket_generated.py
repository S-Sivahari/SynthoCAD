import cadquery as cq
import math

# --- part_1: Sprocket_Disc ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(44.5)
wp = wp.moveTo(0.0, 0.0).circle(14.0)
wp = wp.extrude(12.0)
result = wp

# --- part_2: Teeth ---
wp = cq.Workplane('XY').transformed(
    offset=(43.5, -4.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0)
wp = wp.lineTo(7.5, 0.0)
wp = wp.lineTo(7.5, 8.0)
wp = wp.lineTo(0.0, 8.0)
wp = wp.lineTo(0.0, 0.0)
wp = wp.close()
wp = wp.extrude(12.0)
pattern_original = wp
for i in range(1, 24):
    angle = 15.0 * i
    wp = wp.union(pattern_original.rotate((0.0, 0.0, 0.0), (0.0, 0.0, 1.0), angle))
result = result.union(wp)

# --- part_3: Hub ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 12.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(25.0)
wp = wp.moveTo(0.0, 0.0).circle(14.0)
wp = wp.extrude(18.0)
result = result.union(wp)

cq.exporters.export(result, 'timing_chain_sprocket.step')