import cadquery as cq
import math

# --- part_1: Tank Body Shell ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(-300.0, -250.0)
wp = wp.lineTo(300.0, -250.0)
wp = wp.lineTo(300.0, 250.0)
wp = wp.lineTo(-300.0, 250.0)
wp = wp.lineTo(-300.0, -250.0)
wp = wp.close()
wp = wp.moveTo(-295.0, -245.0)
wp = wp.lineTo(295.0, -245.0)
wp = wp.lineTo(295.0, 245.0)
wp = wp.lineTo(-295.0, 245.0)
wp = wp.lineTo(-295.0, -245.0)
wp = wp.close()
wp = wp.extrude(200.0)
result = wp

# --- part_2: Filler Neck Boss ---
wp = cq.Workplane('XY').transformed(
    offset=(100.0, 440.0, 200.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(20.0)
wp = wp.extrude(60.0)
result = result.union(wp)

# --- part_3: Pump Module Flange ---
wp = cq.Workplane('XY').transformed(
    offset=(300.0, 250.0, 200.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(30.0)
wp = wp.extrude(12.0)
result = result.union(wp)

cq.exporters.export(result, 'fuel_tank_saddle.step')