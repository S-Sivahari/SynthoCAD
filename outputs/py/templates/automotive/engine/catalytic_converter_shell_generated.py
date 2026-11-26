import cadquery as cq
import math

# --- part_1: Main_Shell ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(60.0)
wp = wp.moveTo(0.0, 0.0).circle(58.0)
wp = wp.extrude(250.0)
result = wp

# --- part_2: Outlet_Cone ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 250.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(30.0)
wp = wp.moveTo(0.0, 0.0).circle(28.0)
wp = wp.extrude(60.0)
result = result.union(wp)

cq.exporters.export(result, 'catalytic_converter_shell.step')