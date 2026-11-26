import cadquery as cq
import math

# --- part_1: Shaft_Core ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(16.0)
wp = wp.extrude(320.0)
result = wp

# --- part_2: First_Gear_Cluster ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 20.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(47.5)
wp = wp.moveTo(0.0, 0.0).circle(16.0)
wp = wp.extrude(28.0)
result = result.union(wp)

# --- part_3: Second_Gear_Cluster ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 80.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(55.0)
wp = wp.moveTo(0.0, 0.0).circle(16.0)
wp = wp.extrude(28.0)
result = result.union(wp)

# --- part_4: Third_Gear_Cluster ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 150.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(64.0)
wp = wp.moveTo(0.0, 0.0).circle(16.0)
wp = wp.extrude(28.0)
result = result.union(wp)

# --- part_5: Fourth_Gear_Cluster ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 222.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(74.0)
wp = wp.moveTo(0.0, 0.0).circle(16.0)
wp = wp.extrude(28.0)
result = result.union(wp)

cq.exporters.export(result, 'countershaft.step')