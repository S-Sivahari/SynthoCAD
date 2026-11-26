import cadquery as cq
import math

# --- part_1: Standoff_Body ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(3.0)
wp = wp.extrude(10.0)
result = wp

# --- part_2: Thread_Hole ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(1.5)
wp = wp.extrude(10.0)
result = result.cut(wp)

cq.exporters.export(result, 'pcb_standoff.step')