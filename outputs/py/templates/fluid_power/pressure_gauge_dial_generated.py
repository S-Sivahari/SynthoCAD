import cadquery as cq
import math

# --- part_1: Gauge Case ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(31.5)
wp = wp.extrude(14.0)
result = wp

# --- part_2: Dial Face Rim ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 13.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(30.5)
wp = wp.extrude(2.0)
result = result.union(wp)

# --- part_3: Bottom Entry Thread Shank ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, -16.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(6.0)
wp = wp.extrude(16.0)
result = result.union(wp)

cq.exporters.export(result, 'pressure_gauge_dial.step')