import cadquery as cq
import math

# --- part_1: Base Plate ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(-50.0, -40.0)
wp = wp.lineTo(50.0, -40.0)
wp = wp.lineTo(50.0, 40.0)
wp = wp.lineTo(-50.0, 40.0)
wp = wp.lineTo(-50.0, -40.0)
wp = wp.close()
wp = wp.extrude(5.0)
result = wp

# --- part_2: Fin 9 ---
wp = cq.Workplane('XY').transformed(
    offset=(52.0, -40.0, 5.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(-0.75, -40.0)
wp = wp.lineTo(0.75, -40.0)
wp = wp.lineTo(0.75, 40.0)
wp = wp.lineTo(-0.75, 40.0)
wp = wp.lineTo(-0.75, -40.0)
wp = wp.close()
wp = wp.extrude(30.0)
result = result.union(wp)

# --- part_3: Fin 10 ---
wp = cq.Workplane('XY').transformed(
    offset=(58.5, -40.0, 5.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(-0.75, -40.0)
wp = wp.lineTo(0.75, -40.0)
wp = wp.lineTo(0.75, 40.0)
wp = wp.lineTo(-0.75, 40.0)
wp = wp.lineTo(-0.75, -40.0)
wp = wp.close()
wp = wp.extrude(30.0)
result = result.union(wp)

# --- part_4: Fin 11 ---
wp = cq.Workplane('XY').transformed(
    offset=(65.0, -40.0, 5.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(-0.75, -40.0)
wp = wp.lineTo(0.75, -40.0)
wp = wp.lineTo(0.75, 40.0)
wp = wp.lineTo(-0.75, 40.0)
wp = wp.lineTo(-0.75, -40.0)
wp = wp.close()
wp = wp.extrude(30.0)
result = result.union(wp)

# --- part_5: Fin 12 ---
wp = cq.Workplane('XY').transformed(
    offset=(71.5, -40.0, 5.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(-0.75, -40.0)
wp = wp.lineTo(0.75, -40.0)
wp = wp.lineTo(0.75, 40.0)
wp = wp.lineTo(-0.75, 40.0)
wp = wp.lineTo(-0.75, -40.0)
wp = wp.close()
wp = wp.extrude(30.0)
result = result.union(wp)

# --- part_6: Fin 1 ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, -40.0, 5.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(-0.75, -40.0)
wp = wp.lineTo(0.75, -40.0)
wp = wp.lineTo(0.75, 40.0)
wp = wp.lineTo(-0.75, 40.0)
wp = wp.lineTo(-0.75, -40.0)
wp = wp.close()
wp = wp.extrude(30.0)
result = result.union(wp)

# --- part_7: Fin 2 ---
wp = cq.Workplane('XY').transformed(
    offset=(6.5, -40.0, 5.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(-0.75, -40.0)
wp = wp.lineTo(0.75, -40.0)
wp = wp.lineTo(0.75, 40.0)
wp = wp.lineTo(-0.75, 40.0)
wp = wp.lineTo(-0.75, -40.0)
wp = wp.close()
wp = wp.extrude(30.0)
result = result.union(wp)

# --- part_8: Fin 3 ---
wp = cq.Workplane('XY').transformed(
    offset=(13.0, -40.0, 5.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(-0.75, -40.0)
wp = wp.lineTo(0.75, -40.0)
wp = wp.lineTo(0.75, 40.0)
wp = wp.lineTo(-0.75, 40.0)
wp = wp.lineTo(-0.75, -40.0)
wp = wp.close()
wp = wp.extrude(30.0)
result = result.union(wp)

# --- part_9: Fin 4 ---
wp = cq.Workplane('XY').transformed(
    offset=(19.5, -40.0, 5.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(-0.75, -40.0)
wp = wp.lineTo(0.75, -40.0)
wp = wp.lineTo(0.75, 40.0)
wp = wp.lineTo(-0.75, 40.0)
wp = wp.lineTo(-0.75, -40.0)
wp = wp.close()
wp = wp.extrude(30.0)
result = result.union(wp)

# --- part_10: Fin 5 ---
wp = cq.Workplane('XY').transformed(
    offset=(26.0, -40.0, 5.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(-0.75, -40.0)
wp = wp.lineTo(0.75, -40.0)
wp = wp.lineTo(0.75, 40.0)
wp = wp.lineTo(-0.75, 40.0)
wp = wp.lineTo(-0.75, -40.0)
wp = wp.close()
wp = wp.extrude(30.0)
result = result.union(wp)

# --- part_11: Fin 6 ---
wp = cq.Workplane('XY').transformed(
    offset=(32.5, -40.0, 5.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(-0.75, -40.0)
wp = wp.lineTo(0.75, -40.0)
wp = wp.lineTo(0.75, 40.0)
wp = wp.lineTo(-0.75, 40.0)
wp = wp.lineTo(-0.75, -40.0)
wp = wp.close()
wp = wp.extrude(30.0)
result = result.union(wp)

# --- part_12: Fin 7 ---
wp = cq.Workplane('XY').transformed(
    offset=(39.0, -40.0, 5.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(-0.75, -40.0)
wp = wp.lineTo(0.75, -40.0)
wp = wp.lineTo(0.75, 40.0)
wp = wp.lineTo(-0.75, 40.0)
wp = wp.lineTo(-0.75, -40.0)
wp = wp.close()
wp = wp.extrude(30.0)
result = result.union(wp)

# --- part_13: Fin 8 ---
wp = cq.Workplane('XY').transformed(
    offset=(45.5, -40.0, 5.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(-0.75, -40.0)
wp = wp.lineTo(0.75, -40.0)
wp = wp.lineTo(0.75, 40.0)
wp = wp.lineTo(-0.75, 40.0)
wp = wp.lineTo(-0.75, -40.0)
wp = wp.close()
wp = wp.extrude(30.0)
result = result.union(wp)

cq.exporters.export(result, 'heatsink_fin_array.step')