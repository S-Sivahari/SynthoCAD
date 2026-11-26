import cadquery as cq
import math

# --- part_1: Flange_Plate ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0)
wp = wp.lineTo(170.0, 0.0)
wp = wp.lineTo(170.0, 55.0)
wp = wp.lineTo(0.0, 55.0)
wp = wp.lineTo(0.0, 0.0)
wp = wp.close()
wp = wp.extrude(12.0)
result = wp

# --- part_2: Port_1 ---
wp = cq.Workplane('XY').transformed(
    offset=(21.0, 27.5, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(18.0)
wp = wp.extrude(12.0)
result = result.cut(wp)

# --- part_3: Port_2 ---
wp = cq.Workplane('XY').transformed(
    offset=(60.0, 27.5, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(18.0)
wp = wp.extrude(12.0)
result = result.cut(wp)

# --- part_4: Port_3 ---
wp = cq.Workplane('XY').transformed(
    offset=(110.0, 27.5, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(18.0)
wp = wp.extrude(12.0)
result = result.cut(wp)

# --- part_5: Port_4 ---
wp = cq.Workplane('XY').transformed(
    offset=(149.0, 27.5, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(18.0)
wp = wp.extrude(12.0)
result = result.cut(wp)

cq.exporters.export(result, 'exhaust_manifold_flange.step')