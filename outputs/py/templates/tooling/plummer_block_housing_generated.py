import cadquery as cq
import math

# --- part_1: Base_Plate ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0)
wp = wp.lineTo(160.0, 0.0)
wp = wp.lineTo(160.0, 52.0)
wp = wp.lineTo(0.0, 52.0)
wp = wp.lineTo(0.0, 0.0)
wp = wp.close()
wp = wp.extrude(20.0)
result = wp

# --- part_2: Bearing_Housing_Cylinder ---
wp = cq.Workplane('XY').transformed(
    offset=(80.0, 52.0, 50.0),
    rotate=(90.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(45.0)
wp = wp.extrude(52.0)
result = result.union(wp)

# --- part_3: Bearing_Bore ---
wp = cq.Workplane('XY').transformed(
    offset=(80.0, 52.0, 50.0),
    rotate=(90.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(26.0)
wp = wp.extrude(52.0)
result = result.cut(wp)

# --- part_4: Holddown_Bolt_Holes ---
wp = cq.Workplane('XY').transformed(
    offset=(15.0, 26.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(9.0).extrude(20.0)
pattern_original = wp
for i in range(1, 2):
    offset = (1.0*130.0*i, 0.0*130.0*i, 0.0*130.0*i)
    wp = wp.union(pattern_original.translate(offset))
result = result.cut(wp)

# --- part_5: Cap_Bolt_Holes ---
wp = cq.Workplane('XY').transformed(
    offset=(60.0, 26.0, 95.0),
    rotate=(180.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(6.0).extrude(25.0)
pattern_original = wp
for i in range(1, 2):
    offset = (1.0*40.0*i, 0.0*40.0*i, 0.0*40.0*i)
    wp = wp.union(pattern_original.translate(offset))
result = result.cut(wp)

# --- part_6: Oil_Lubrication_Hole ---
wp = cq.Workplane('XY').transformed(
    offset=(80.0, 26.0, 95.0),
    rotate=(180.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(3.0).extrude(50.0)
result = result.cut(wp)
try:
    result = result.edges('<Z').fillet(5.0)
except Exception:
    print('WARNING: fillet of size 5.0 could not be applied and was skipped')

cq.exporters.export(result, 'plummer_block_housing.step')