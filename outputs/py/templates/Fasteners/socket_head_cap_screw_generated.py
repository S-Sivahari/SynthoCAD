import cadquery as cq
import math

# --- part_1: Socket_Head ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(6.5)
wp = wp.extrude(8.0)
result = wp

# --- part_2: Hex_Socket ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 2.0),
    rotate=(0.0, 0.0, 0.0)
).transformed(offset=(0, 0, -6.0))
wp = wp.moveTo(3.0, 0.0)
wp = wp.lineTo(3.0, 1.732)
wp = wp.lineTo(1.5, 2.598)
wp = wp.lineTo(-1.5, 2.598)
wp = wp.lineTo(-3.0, 1.732)
wp = wp.lineTo(-3.0, -1.732)
wp = wp.lineTo(-1.5, -2.598)
wp = wp.lineTo(1.5, -2.598)
wp = wp.lineTo(3.0, -1.732)
wp = wp.lineTo(3.0, 0.0)
wp = wp.close()
wp = wp.extrude(6.0)
result = result.cut(wp)

# --- part_3: Screw_Shaft ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, -40.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(4.0)
wp = wp.extrude(40.0)
result = result.union(wp)

cq.exporters.export(result, 'socket_head_cap_screw.step')