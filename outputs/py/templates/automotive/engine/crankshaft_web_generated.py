import cadquery as cq
import math

# --- part_1: Web_Disc ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(60.0)
wp = wp.extrude(25.0)
result = wp

# --- part_2: Crank_Pin_Journal ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 48.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(24.0)
wp = wp.extrude(25.0)
result = result.union(wp)

cq.exporters.export(result, 'crankshaft_web.step')