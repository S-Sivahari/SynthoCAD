import cadquery as cq
import math

# --- part_1: Frame Top Face ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(-400.0, -300.0)
wp = wp.lineTo(400.0, -300.0)
wp = wp.lineTo(400.0, 300.0)
wp = wp.lineTo(-400.0, 300.0)
wp = wp.lineTo(-400.0, -300.0)
wp = wp.close()
wp = wp.moveTo(-380.0, -280.0)
wp = wp.lineTo(380.0, -280.0)
wp = wp.lineTo(380.0, 280.0)
wp = wp.lineTo(-380.0, 280.0)
wp = wp.lineTo(-380.0, -280.0)
wp = wp.close()
wp = wp.extrude(4.0)
result = wp

# --- part_2: Frame Bottom Face ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, -35.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(-400.0, -300.0)
wp = wp.lineTo(400.0, -300.0)
wp = wp.lineTo(400.0, 300.0)
wp = wp.lineTo(-400.0, 300.0)
wp = wp.lineTo(-400.0, -300.0)
wp = wp.close()
wp = wp.moveTo(-380.0, -280.0)
wp = wp.lineTo(380.0, -280.0)
wp = wp.lineTo(380.0, 280.0)
wp = wp.lineTo(-380.0, 280.0)
wp = wp.lineTo(-380.0, -280.0)
wp = wp.close()
wp = wp.extrude(4.0)
result = result.union(wp)

# --- part_3: Left Side Wall ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, -35.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(-2.0, -300.0)
wp = wp.lineTo(2.0, -300.0)
wp = wp.lineTo(2.0, 300.0)
wp = wp.lineTo(-2.0, 300.0)
wp = wp.lineTo(-2.0, -300.0)
wp = wp.close()
wp = wp.extrude(35.0)
result = result.union(wp)

# --- part_4: Right Side Wall ---
wp = cq.Workplane('XY').transformed(
    offset=(796.0, 0.0, -35.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(-2.0, -300.0)
wp = wp.lineTo(2.0, -300.0)
wp = wp.lineTo(2.0, 300.0)
wp = wp.lineTo(-2.0, 300.0)
wp = wp.lineTo(-2.0, -300.0)
wp = wp.close()
wp = wp.extrude(35.0)
result = result.union(wp)

# --- part_5: Front Drain Channel Flange ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, -12.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(-400.0, -6.0)
wp = wp.lineTo(400.0, -6.0)
wp = wp.lineTo(400.0, 6.0)
wp = wp.lineTo(-400.0, 6.0)
wp = wp.lineTo(-400.0, -6.0)
wp = wp.close()
wp = wp.extrude(3.0)
result = result.union(wp)

# --- part_6: Rear Drain Channel Flange ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 600.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(-400.0, -6.0)
wp = wp.lineTo(400.0, -6.0)
wp = wp.lineTo(400.0, 6.0)
wp = wp.lineTo(-400.0, 6.0)
wp = wp.lineTo(-400.0, -6.0)
wp = wp.close()
wp = wp.extrude(3.0)
result = result.union(wp)

cq.exporters.export(result, 'sunroof_frame.step')