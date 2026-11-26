import cadquery as cq
import math

# --- part_1: Round_Head ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(8.0)
wp = wp.extrude(7.5)
result = wp

# --- part_2: Square_Neck ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 7.5),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(-4.0, -4.0)
wp = wp.lineTo(4.0, -4.0)
wp = wp.lineTo(4.0, 4.0)
wp = wp.lineTo(-4.0, 4.0)
wp = wp.lineTo(-4.0, -4.0)
wp = wp.close()
wp = wp.extrude(5.0)
result = result.union(wp)

# --- part_3: Threaded_Shaft ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 12.5),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(4.0)
wp = wp.extrude(40.0)
result = result.union(wp)

cq.exporters.export(result, 'carriage_bolt.step')