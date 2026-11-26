import cadquery as cq
import math

# --- part_1: Intrusion Beam Tube ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(15.0)
wp = wp.moveTo(0.0, 0.0).circle(13.0)
wp = wp.extrude(980.0)
result = wp

# --- part_2: Left End Bracket ---
wp = cq.Workplane('XY').transformed(
    offset=(-20.0, -15.0, -60.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(-20.0, -30.0)
wp = wp.lineTo(20.0, -30.0)
wp = wp.lineTo(20.0, 30.0)
wp = wp.lineTo(-20.0, 30.0)
wp = wp.lineTo(-20.0, -30.0)
wp = wp.close()
wp = wp.extrude(3.0)
result = result.union(wp)

# --- part_3: Right End Bracket ---
wp = cq.Workplane('XY').transformed(
    offset=(-20.0, -15.0, 980.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(-20.0, -30.0)
wp = wp.lineTo(20.0, -30.0)
wp = wp.lineTo(20.0, 30.0)
wp = wp.lineTo(-20.0, 30.0)
wp = wp.lineTo(-20.0, -30.0)
wp = wp.close()
wp = wp.extrude(3.0)
result = result.union(wp)

cq.exporters.export(result, 'door_impact_beam.step')