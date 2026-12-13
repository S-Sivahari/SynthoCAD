import cadquery as cq
import math

# --- part_1: Tank Shell ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(60.0)
wp = wp.moveTo(0.0, 0.0).circle(56.5)
wp = wp.extrude(180.0)
result = wp

# --- part_2: Domed Top Cap ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 180.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.transformed(rotate=(90, 0, 0))
wp = wp.moveTo(0.0, 0.0)
wp = wp.lineTo(60.0, 0.0)
wp = wp.lineTo(19.0, 30.0)
wp = wp.lineTo(0.0, 30.0)
wp = wp.lineTo(0.0, 0.0)
wp = wp.close()
wp = wp.revolve(360.0, (0.0, 0.0, 0.0), (0.0, 1.0, 0.0))
result = result.union(wp)

# --- part_3: Bottom Cap ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
).transformed(offset=(0, 0, -8.0))
wp = wp.moveTo(0.0, 0.0).circle(60.0)
wp = wp.extrude(8.0)
result = result.union(wp)

# --- part_4: Filler/Pressure Neck ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 205.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(19.0)
wp = wp.extrude(25.0)
result = result.union(wp)

cq.exporters.export(result, 'expansion_tank.step')