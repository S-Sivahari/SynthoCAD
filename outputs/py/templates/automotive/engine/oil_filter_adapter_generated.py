import cadquery as cq
import math

# --- part_1: Adapter_Body ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0)
wp = wp.lineTo(80.0, 0.0)
wp = wp.lineTo(80.0, 60.0)
wp = wp.lineTo(0.0, 60.0)
wp = wp.lineTo(0.0, 0.0)
wp = wp.close()
wp = wp.extrude(30.0)
result = wp

# --- part_2: Oil_In_Port ---
wp = cq.Workplane('XY').transformed(
    offset=(20.0, 30.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(10.0)
wp = wp.extrude(30.0)
result = result.cut(wp)

# --- part_3: Oil_Out_Port ---
wp = cq.Workplane('XY').transformed(
    offset=(60.0, 30.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(10.0)
wp = wp.extrude(30.0)
result = result.cut(wp)

cq.exporters.export(result, 'oil_filter_adapter.step')