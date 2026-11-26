import cadquery as cq
import math

# --- part_1: Housing Shell ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(-140.0, -40.0)
wp = wp.lineTo(140.0, -40.0)
wp = wp.lineTo(140.0, 40.0)
wp = wp.lineTo(-140.0, 40.0)
wp = wp.lineTo(-140.0, -40.0)
wp = wp.close()
wp = wp.moveTo(-137.0, -37.0)
wp = wp.lineTo(137.0, -37.0)
wp = wp.lineTo(137.0, 37.0)
wp = wp.lineTo(-137.0, 37.0)
wp = wp.lineTo(-137.0, -37.0)
wp = wp.close()
wp = wp.extrude(60.0)
result = wp

# --- part_2: Angled Reflector Face ---
wp = cq.Workplane('XY').transformed(
    offset=(3.0, 3.0, 3.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(-116.45, -31.45)
wp = wp.lineTo(116.45, -31.45)
wp = wp.lineTo(116.45, 31.45)
wp = wp.lineTo(-116.45, 31.45)
wp = wp.lineTo(-116.45, -31.45)
wp = wp.close()
wp = wp.extrude(3.0)
result = result.union(wp)

# --- part_3: Mounting Tab ---
wp = cq.Workplane('XY').transformed(
    offset=(-15.0, 0.0, 30.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(-7.5, -15.0)
wp = wp.lineTo(7.5, -15.0)
wp = wp.lineTo(7.5, 15.0)
wp = wp.lineTo(-7.5, 15.0)
wp = wp.lineTo(-7.5, -15.0)
wp = wp.close()
wp = wp.extrude(3.0)
result = result.union(wp)

cq.exporters.export(result, 'tail_light_reflector.step')