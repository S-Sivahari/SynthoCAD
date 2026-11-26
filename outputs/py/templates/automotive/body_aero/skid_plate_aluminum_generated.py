import cadquery as cq
import math

# --- part_1: Main Plate ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(-300.0, -200.0)
wp = wp.lineTo(300.0, -200.0)
wp = wp.lineTo(300.0, 200.0)
wp = wp.lineTo(-300.0, 200.0)
wp = wp.lineTo(-300.0, -200.0)
wp = wp.close()
wp = wp.extrude(4.0)
result = wp

# --- part_2: Left Stiffening Rib ---
wp = cq.Workplane('XY').transformed(
    offset=(100.0, 0.0, 4.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(-1.5, -200.0)
wp = wp.lineTo(1.5, -200.0)
wp = wp.lineTo(1.5, 200.0)
wp = wp.lineTo(-1.5, 200.0)
wp = wp.lineTo(-1.5, -200.0)
wp = wp.close()
wp = wp.extrude(10.0)
result = result.union(wp)

# --- part_3: Centre Stiffening Rib ---
wp = cq.Workplane('XY').transformed(
    offset=(300.0, 0.0, 4.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(-1.5, -200.0)
wp = wp.lineTo(1.5, -200.0)
wp = wp.lineTo(1.5, 200.0)
wp = wp.lineTo(-1.5, 200.0)
wp = wp.lineTo(-1.5, -200.0)
wp = wp.close()
wp = wp.extrude(10.0)
result = result.union(wp)

# --- part_4: Right Stiffening Rib ---
wp = cq.Workplane('XY').transformed(
    offset=(500.0, 0.0, 4.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(-1.5, -200.0)
wp = wp.lineTo(1.5, -200.0)
wp = wp.lineTo(1.5, 200.0)
wp = wp.lineTo(-1.5, 200.0)
wp = wp.lineTo(-1.5, -200.0)
wp = wp.close()
wp = wp.extrude(10.0)
result = result.union(wp)

cq.exporters.export(result, 'skid_plate_aluminum.step')