import cadquery as cq
import math

# --- part_1: Flange_Rail ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0)
wp = wp.lineTo(380.0, 0.0)
wp = wp.lineTo(380.0, 220.0)
wp = wp.lineTo(0.0, 220.0)
wp = wp.lineTo(0.0, 0.0)
wp = wp.close()
wp = wp.extrude(10.0)
result = wp

# --- part_2: Sump_Body ---
wp = cq.Workplane('XY').transformed(
    offset=(20.0, 20.0, -80.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0)
wp = wp.lineTo(340.0, 0.0)
wp = wp.lineTo(340.0, 180.0)
wp = wp.lineTo(0.0, 180.0)
wp = wp.lineTo(0.0, 0.0)
wp = wp.close()
wp = wp.extrude(80.0)
result = result.union(wp)

# --- part_3: Drain_Plug_Boss ---
wp = cq.Workplane('XY').transformed(
    offset=(60.0, 50.0, -80.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(11.0)
wp = wp.extrude(14.0)
result = result.union(wp)

cq.exporters.export(result, 'oil_pan_sump.step')