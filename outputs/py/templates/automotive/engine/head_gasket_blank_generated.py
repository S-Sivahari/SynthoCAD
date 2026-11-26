import cadquery as cq
import math

# --- part_1: Gasket_Plate ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0)
wp = wp.lineTo(420.0, 0.0)
wp = wp.lineTo(420.0, 165.0)
wp = wp.lineTo(0.0, 165.0)
wp = wp.lineTo(0.0, 0.0)
wp = wp.close()
wp = wp.extrude(1.2)
result = wp

# --- part_2: Bore_Hole_1 ---
wp = cq.Workplane('XY').transformed(
    offset=(41.0, 82.5, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(44.0)
wp = wp.extrude(1.2)
result = result.cut(wp)

# --- part_3: Bore_Hole_2 ---
wp = cq.Workplane('XY').transformed(
    offset=(135.0, 82.5, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(44.0)
wp = wp.extrude(1.2)
result = result.cut(wp)

# --- part_4: Bore_Hole_3 ---
wp = cq.Workplane('XY').transformed(
    offset=(229.0, 82.5, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(44.0)
wp = wp.extrude(1.2)
result = result.cut(wp)

# --- part_5: Bore_Hole_4 ---
wp = cq.Workplane('XY').transformed(
    offset=(323.0, 82.5, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(44.0)
wp = wp.extrude(1.2)
result = result.cut(wp)

cq.exporters.export(result, 'head_gasket_blank.step')