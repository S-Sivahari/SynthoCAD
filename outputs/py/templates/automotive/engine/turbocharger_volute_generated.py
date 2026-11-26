import cadquery as cq
import math

# --- part_1: Spiral_Volute ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(80.0)
wp = wp.moveTo(0.0, 0.0).circle(45.0)
wp = wp.extrude(70.0)
result = wp

# --- part_2: Discharge_Flange_Outlet ---
wp = cq.Workplane('XY').transformed(
    offset=(80.0, 0.0, 35.0),
    rotate=(90.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(30.0)
wp = wp.moveTo(0.0, 0.0).circle(24.0)
wp = wp.extrude(35.0)
result = result.union(wp)

cq.exporters.export(result, 'turbocharger_volute.step')