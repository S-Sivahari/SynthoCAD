import cadquery as cq
import math

# --- part_1: Hex Head ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(-18.0, -18.0)
wp = wp.lineTo(18.0, -18.0)
wp = wp.lineTo(18.0, 18.0)
wp = wp.lineTo(-18.0, 18.0)
wp = wp.lineTo(-18.0, -18.0)
wp = wp.close()
wp = wp.extrude(12.0)
result = wp

# --- part_2: Male Thread ---
wp = cq.Workplane('XY').transformed(
    offset=(-13.35, -13.35, -18.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(13.35)
wp = wp.extrude(18.0)
result = result.union(wp)

# --- part_3: Female Bore ---
wp = cq.Workplane('XY').transformed(
    offset=(-8.0, -8.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(8.0)
wp = wp.extrude(16.0)
result = result.cut(wp)

cq.exporters.export(result, 'reducing_bushing_hex.step')