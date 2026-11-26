import cadquery as cq
import math

# --- part_1: Boss ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(10.0)
wp = wp.extrude(18.0)
result = wp

# --- part_2: Thread_Bore ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 4.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(7.0)
wp = wp.extrude(14.0)
result = result.cut(wp)

cq.exporters.export(result, 'oil_pressure_sensor_boss.step')