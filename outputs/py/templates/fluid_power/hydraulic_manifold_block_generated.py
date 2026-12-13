import cadquery as cq
import math

# --- part_1: Manifold_Block_Body ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0)
wp = wp.lineTo(120.0, 0.0)
wp = wp.lineTo(120.0, 80.0)
wp = wp.lineTo(0.0, 80.0)
wp = wp.lineTo(0.0, 0.0)
wp = wp.close()
wp = wp.extrude(60.0)
result = wp

# --- part_2: Valve_Port_Holes_P ---
wp = cq.Workplane('XY').transformed(
    offset=(25.0, 40.0, 60.0),
    rotate=(180.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(6.0).extrude(50.0)
pattern_original = wp
for i in range(1, 3):
    offset = (1.0*35.0*i, 0.0*35.0*i, 0.0*35.0*i)
    wp = wp.union(pattern_original.translate(offset))
result = result.cut(wp)

# --- part_3: Valve_Port_Holes_T ---
wp = cq.Workplane('XY').transformed(
    offset=(25.0, 55.0, 60.0),
    rotate=(180.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(6.0).extrude(50.0)
pattern_original = wp
for i in range(1, 3):
    offset = (1.0*35.0*i, 0.0*35.0*i, 0.0*35.0*i)
    wp = wp.union(pattern_original.translate(offset))
result = result.cut(wp)

# --- part_4: Main_Pressure_Gallery ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 40.0, 20.0),
    rotate=(0.0, 90.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(4.0).extrude(120.0)
result = result.cut(wp)

# --- part_5: Main_Return_Gallery ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 55.0, 40.0),
    rotate=(0.0, 90.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(4.0).extrude(120.0)
result = result.cut(wp)

# --- part_6: SAE_Inlet_Port ---
wp = cq.Workplane('XY').transformed(
    offset=(12.0, 40.0, 20.0),
    rotate=(0.0, -90.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(9.5).extrude(12.0)
cb = cq.Workplane('XY').transformed(offset=(12.0, 40.0, 20.0), rotate=(0.0, -90.0, 0.0)).transformed(offset=(0.0, 0.0, 9.0))
wp = wp.union(cb.circle(12.5).extrude(3.0))
result = result.cut(wp)

# --- part_7: Mounting_Bolt_Holes ---
wp = cq.Workplane('XY').transformed(
    offset=(10.0, 10.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(5.0).extrude(60.0)
pattern_original = wp
for i in range(1, 2):
    offset = (1.0*100.0*i, 0.0*100.0*i, 0.0*100.0*i)
    wp = wp.union(pattern_original.translate(offset))
result = result.cut(wp)

# --- part_8: Mounting_Bolt_Holes_Rear ---
wp = cq.Workplane('XY').transformed(
    offset=(10.0, 70.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(5.0).extrude(60.0)
pattern_original = wp
for i in range(1, 2):
    offset = (1.0*100.0*i, 0.0*100.0*i, 0.0*100.0*i)
    wp = wp.union(pattern_original.translate(offset))
result = result.cut(wp)

cq.exporters.export(result, 'hydraulic_manifold_block.step')