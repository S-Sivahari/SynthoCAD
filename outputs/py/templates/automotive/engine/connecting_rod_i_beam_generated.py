import cadquery as cq
import math

# --- part_1: Big_End ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(27.5)
wp = wp.moveTo(0.0, 0.0).circle(24.0)
wp = wp.extrude(18.0)
result = wp

# --- part_2: I_Beam_Shank ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 27.5, 5.5),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(-4.0, -47.5)
wp = wp.lineTo(4.0, -47.5)
wp = wp.lineTo(4.0, 47.5)
wp = wp.lineTo(-4.0, 47.5)
wp = wp.lineTo(-4.0, -47.5)
wp = wp.close()
wp = wp.extrude(7.0)
result = result.union(wp)

# --- part_3: Small_End ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 122.5, 3.5),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(12.0)
wp = wp.moveTo(0.0, 0.0).circle(10.0)
wp = wp.extrude(11.0)
result = result.union(wp)

cq.exporters.export(result, 'connecting_rod_i_beam.step')