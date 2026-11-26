import cadquery as cq
import math

# --- part_1: Wing Lobes ---
wp = cq.Workplane('XY').transformed(
    offset=(-16.0, -2.5, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(-6.4, -1.0)
wp = wp.lineTo(6.4, -1.0)
wp = wp.lineTo(6.4, 1.0)
wp = wp.lineTo(-6.4, 1.0)
wp = wp.lineTo(-6.4, -1.0)
wp = wp.close()
wp = wp.extrude(14.0)
result = wp

# --- part_2: Threaded Shank ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, -25.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(3.0)
wp = wp.extrude(25.0)
result = result.union(wp)

cq.exporters.export(result, 'wing_screw_head.step')