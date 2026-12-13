import cadquery as cq
import math

# --- part_1: Base_Plate ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0)
wp = wp.lineTo(180.0, 0.0)
wp = wp.lineTo(180.0, 120.0)
wp = wp.lineTo(0.0, 120.0)
wp = wp.lineTo(0.0, 0.0)
wp = wp.close()
wp = wp.extrude(30.0)
result = wp

# --- part_2: Upper_Body_Block ---
wp = cq.Workplane('XY').transformed(
    offset=(20.0, 10.0, 30.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0)
wp = wp.lineTo(140.0, 0.0)
wp = wp.lineTo(140.0, 100.0)
wp = wp.lineTo(0.0, 100.0)
wp = wp.lineTo(0.0, 0.0)
wp = wp.close()
wp = wp.extrude(90.0)
result = result.union(wp)

# --- part_3: Quill_Bore ---
wp = cq.Workplane('XY').transformed(
    offset=(20.0, 60.0, 80.0),
    rotate=(0.0, 90.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(20.0)
wp = wp.extrude(90.0)
result = result.cut(wp)

# --- part_4: Taper_Bore_MT3 ---
wp = cq.Workplane('XY').transformed(
    offset=(110.0, 60.0, 80.0),
    rotate=(0.0, 90.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(12.5)
wp = wp.extrude(50.0)
result = result.cut(wp)

# --- part_5: Base_Clamp_Slot ---
wp = cq.Workplane('XY').transformed(
    offset=(60.0, 51.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0)
wp = wp.lineTo(60.0, 0.0)
wp = wp.lineTo(60.0, 18.0)
wp = wp.lineTo(0.0, 18.0)
wp = wp.lineTo(0.0, 0.0)
wp = wp.close()
wp = wp.extrude(30.0)
result = result.cut(wp)

# --- part_6: Quill_Lock_Hole ---
wp = cq.Workplane('XY').transformed(
    offset=(90.0, 60.0, 95.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(6.0).extrude(25.0)
result = result.cut(wp)
try:
    result = result.edges().fillet(3.0)
except Exception:
    print('WARNING: fillet of size 3.0 could not be applied and was skipped')

cq.exporters.export(result, 'lathe_tailstock_body.step')