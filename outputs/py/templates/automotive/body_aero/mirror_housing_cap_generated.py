import cadquery as cq
import math

# --- part_1: Housing Shell ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(-27.0, -18.0)
wp = wp.lineTo(27.0, -18.0)
wp = wp.lineTo(27.0, 18.0)
wp = wp.lineTo(-27.0, 18.0)
wp = wp.lineTo(-27.0, -18.0)
wp = wp.close()
wp = wp.extrude(70.0)
result = wp

# --- part_2: Pivot Socket Boss ---
wp = cq.Workplane('XY').transformed(
    offset=(80.0, 110.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(10.0)
wp = wp.extrude(20.0)
result = result.union(wp)

cq.exporters.export(result, 'mirror_housing_cap.step')