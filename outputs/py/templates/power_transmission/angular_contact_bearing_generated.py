import cadquery as cq
import math

# --- part_1: Angular_Contact_Bearing ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(26.0)
wp = wp.moveTo(0.0, 0.0).circle(12.5)
wp = wp.extrude(15.0)
result = wp

cq.exporters.export(result, 'angular_contact_bearing.step')