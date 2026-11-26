import cadquery as cq
import math

# --- part_1: Big_End_Ring ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(33.0)
wp = wp.moveTo(0.0, 0.0).circle(25.0)
wp = wp.extrude(22.0)
result = wp

# --- part_2: Rod_Beam ---
wp = cq.Workplane('XY').transformed(
    offset=(-9.0, -140.0, 4.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0)
wp = wp.lineTo(18.0, 0.0)
wp = wp.lineTo(18.0, 140.0)
wp = wp.lineTo(0.0, 140.0)
wp = wp.lineTo(0.0, 0.0)
wp = wp.close()
wp = wp.extrude(14.0)
result = result.union(wp)

# --- part_3: Small_End_Ring ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, -140.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(17.0)
wp = wp.moveTo(0.0, 0.0).circle(11.0)
wp = wp.extrude(22.0)
result = result.union(wp)

cq.exporters.export(result, 'connecting_rod.step')