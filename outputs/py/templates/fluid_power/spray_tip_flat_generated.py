import cadquery as cq
import math

# --- part_1: Thread Body ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(7.0)
wp = wp.extrude(12.0)
result = wp

# --- part_2: Tip Body ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 12.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(5.0)
wp = wp.extrude(10.0)
result = result.union(wp)

# --- part_3: Orifice Slot ---
wp = cq.Workplane('XY').transformed(
    offset=(-0.6, -2.5, 18.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(-0.6, -2.5)
wp = wp.lineTo(0.6, -2.5)
wp = wp.lineTo(0.6, 2.5)
wp = wp.lineTo(-0.6, 2.5)
wp = wp.lineTo(-0.6, -2.5)
wp = wp.close()
wp = wp.extrude(4.0)
result = result.cut(wp)

cq.exporters.export(result, 'spray_tip_flat.step')