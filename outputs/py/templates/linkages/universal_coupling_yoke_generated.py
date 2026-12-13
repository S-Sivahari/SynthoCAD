import cadquery as cq
import math

# --- part_1: Hub_Cylinder ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, -10.0, 0.0),
    rotate=(90.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(20.0)
wp = wp.extrude(40.0)
result = wp

# --- part_2: Yoke_Base ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, -25.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(-30.0, -10.0)
wp = wp.lineTo(30.0, -10.0)
wp = wp.lineTo(30.0, 0.0)
wp = wp.lineTo(-30.0, 0.0)
wp = wp.lineTo(-30.0, -10.0)
wp = wp.close()
wp = wp.extrude(50.0)
result = result.union(wp)

# --- part_3: Shaft_Bore ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(90.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(12.5)
wp = wp.extrude(50.0)
result = result.cut(wp)

# --- part_4: Left_Yoke_Prong ---
wp = cq.Workplane('XY').transformed(
    offset=(-30.0, 0.0, -25.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0)
wp = wp.lineTo(10.0, 0.0)
wp = wp.lineTo(10.0, 40.0)
wp = wp.lineTo(0.0, 40.0)
wp = wp.lineTo(0.0, 0.0)
wp = wp.close()
wp = wp.extrude(50.0)
result = result.union(wp)

# --- part_5: Right_Yoke_Prong ---
wp = cq.Workplane('XY').transformed(
    offset=(20.0, 0.0, -25.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0)
wp = wp.lineTo(10.0, 0.0)
wp = wp.lineTo(10.0, 40.0)
wp = wp.lineTo(0.0, 40.0)
wp = wp.lineTo(0.0, 0.0)
wp = wp.close()
wp = wp.extrude(50.0)
result = result.union(wp)

# --- part_6: Cross_Pin_Holes ---
wp = cq.Workplane('XY').transformed(
    offset=(-30.0, 20.0, 0.0),
    rotate=(0.0, 90.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(6.0).extrude(60.0)
result = result.cut(wp)

# --- part_7: Keyway ---
wp = cq.Workplane('XY').transformed(
    offset=(8.5, 0.0, -4.0),
    rotate=(90.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0)
wp = wp.lineTo(8.0, 0.0)
wp = wp.lineTo(8.0, 4.0)
wp = wp.lineTo(0.0, 4.0)
wp = wp.lineTo(0.0, 0.0)
wp = wp.close()
wp = wp.extrude(50.0)
result = result.cut(wp)

# --- part_8: Set_Screw_Hole ---
wp = cq.Workplane('XY').transformed(
    offset=(20.0, -30.0, 0.0),
    rotate=(0.0, -90.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(3.0).extrude(20.0)
result = result.cut(wp)

cq.exporters.export(result, 'universal_coupling_yoke.step')