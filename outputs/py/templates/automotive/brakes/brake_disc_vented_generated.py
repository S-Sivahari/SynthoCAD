import cadquery as cq
import math

# --- part_1: Outer Friction Face ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(140.0)
wp = wp.moveTo(0.0, 0.0).circle(60.0)
wp = wp.extrude(7.0)
result = wp

# --- part_2: Ventilation Ring ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 7.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(140.0)
wp = wp.moveTo(0.0, 0.0).circle(60.0)
wp = wp.extrude(11.0)
result = result.union(wp)

# --- part_3: Inner Friction Face ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 18.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(140.0)
wp = wp.moveTo(0.0, 0.0).circle(60.0)
wp = wp.extrude(7.0)
result = result.union(wp)

# --- part_4: Top Hat Hub ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, -30.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(50.0)
wp = wp.moveTo(0.0, 0.0).circle(34.0)
wp = wp.extrude(30.0)
result = result.union(wp)

cq.exporters.export(result, 'brake_disc_vented.step')