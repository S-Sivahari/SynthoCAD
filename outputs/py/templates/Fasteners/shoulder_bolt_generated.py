import cadquery as cq
import math

# --- part_1: Socket_Head ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(6.5)
wp = wp.extrude(6.0)
result = wp

# --- part_2: Shoulder_Section ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, -25.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(5.0)
wp = wp.extrude(25.0)
result = result.union(wp)

# --- part_3: Threaded_Section ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, -40.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(4.0)
wp = wp.extrude(15.0)
result = result.union(wp)

cq.exporters.export(result, 'shoulder_bolt.step')