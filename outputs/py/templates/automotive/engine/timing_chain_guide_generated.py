import cadquery as cq
import math

# --- part_1: Guide_Rail_Backing ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(-125.0, -9.0)
wp = wp.lineTo(125.0, -9.0)
wp = wp.lineTo(125.0, 9.0)
wp = wp.lineTo(-125.0, 9.0)
wp = wp.lineTo(-125.0, -9.0)
wp = wp.close()
wp = wp.extrude(8.0)
result = wp

# --- part_2: Wear_Shoe ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 8.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(-125.0, -9.0)
wp = wp.lineTo(125.0, -9.0)
wp = wp.lineTo(125.0, 9.0)
wp = wp.lineTo(-125.0, 9.0)
wp = wp.lineTo(-125.0, -9.0)
wp = wp.close()
wp = wp.extrude(4.0)
result = result.union(wp)

cq.exporters.export(result, 'timing_chain_guide.step')