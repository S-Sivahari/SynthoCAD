import cadquery as cq
import math

# --- part_1: Seat_Insert ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(18.0)
wp = wp.moveTo(0.0, 0.0).circle(15.0)
wp = wp.extrude(7.0)
result = wp

cq.exporters.export(result, 'valve_seat_insert.step')