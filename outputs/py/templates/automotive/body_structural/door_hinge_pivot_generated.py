import cadquery as cq
import math

# --- part_1: Body-Side Mounting Plate ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(-25.0, -40.0)
wp = wp.lineTo(25.0, -40.0)
wp = wp.lineTo(25.0, 40.0)
wp = wp.lineTo(-25.0, 40.0)
wp = wp.lineTo(-25.0, -40.0)
wp = wp.close()
wp = wp.extrude(4.0)
result = wp

# --- part_2: Door-Side Mounting Plate ---
wp = cq.Workplane('XY').transformed(
    offset=(50.0, 80.0, 0.0),
    rotate=(90.0, 0.0, 0.0)
)
wp = wp.moveTo(-25.0, -40.0)
wp = wp.lineTo(25.0, -40.0)
wp = wp.lineTo(25.0, 40.0)
wp = wp.lineTo(-25.0, 40.0)
wp = wp.lineTo(-25.0, -40.0)
wp = wp.close()
wp = wp.extrude(4.0)
result = result.union(wp)

# --- part_3: Knuckle Barrel ---
wp = cq.Workplane('XY').transformed(
    offset=(46.0, 25.0, 4.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(8.0)
wp = wp.extrude(30.0)
result = result.union(wp)

cq.exporters.export(result, 'door_hinge_pivot.step')