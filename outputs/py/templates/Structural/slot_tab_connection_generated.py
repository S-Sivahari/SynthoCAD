import cadquery as cq
import math

# --- part_1: Base Panel Element ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(-15.0, -10.0)
wp = wp.lineTo(15.0, -10.0)
wp = wp.lineTo(15.0, 10.0)
wp = wp.lineTo(-15.0, 10.0)
wp = wp.lineTo(-15.0, -10.0)
wp = wp.close()
wp = wp.extrude(3.0)
result = wp

# --- part_2: Tab Projection ---
wp = cq.Workplane('XY').transformed(
    offset=(9.0, 20.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(-6.0, -4.0)
wp = wp.lineTo(6.0, -4.0)
wp = wp.lineTo(6.0, 4.0)
wp = wp.lineTo(-6.0, 4.0)
wp = wp.lineTo(-6.0, -4.0)
wp = wp.close()
wp = wp.extrude(3.0)
result = result.union(wp)

cq.exporters.export(result, 'slot_tab_connection.step')