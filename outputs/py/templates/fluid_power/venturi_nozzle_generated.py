import cadquery as cq
import math

# --- part_1: Venturi_Body ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.transformed(rotate=(90, 0, 0))
wp = wp.moveTo(25.0, 0.0)
wp = wp.lineTo(30.0, 0.0)
wp = wp.lineTo(30.0, 10.0)
wp = wp.lineTo(17.5, 40.0)
wp = wp.lineTo(17.5, 55.0)
wp = wp.lineTo(30.0, 115.0)
wp = wp.lineTo(30.0, 125.0)
wp = wp.lineTo(25.0, 125.0)
wp = wp.lineTo(25.0, 115.0)
wp = wp.lineTo(12.5, 55.0)
wp = wp.lineTo(12.5, 40.0)
wp = wp.lineTo(25.0, 10.0)
wp = wp.lineTo(25.0, 0.0)
wp = wp.close()
wp = wp.revolve(360.0, (0.0, 0.0, 0.0), (0.0, 1.0, 0.0))
result = wp

# --- part_2: Inlet_Flange ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(40.0)
wp = wp.extrude(10.0)
result = result.union(wp)

# --- part_3: Outlet_Flange ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 115.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(40.0)
wp = wp.extrude(10.0)
result = result.union(wp)

# --- part_4: Inlet_Flange_Bolt_Holes ---
wp = cq.Workplane('XY').transformed(
    offset=(32.5, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(5.0).extrude(10.0)
pattern_original = wp
for i in range(1, 4):
    angle = 90.0 * i
    wp = wp.union(pattern_original.rotate((0.0, 0.0, 0.0), (0.0, 0.0, 1.0), angle))
result = result.cut(wp)

# --- part_5: Outlet_Flange_Bolt_Holes ---
wp = cq.Workplane('XY').transformed(
    offset=(32.5, 0.0, 115.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(5.0).extrude(10.0)
pattern_original = wp
for i in range(1, 4):
    angle = 90.0 * i
    wp = wp.union(pattern_original.rotate((0.0, 0.0, 115.0), (0.0, 0.0, 116.0), angle))
result = result.cut(wp)

# --- part_6: Inlet_Pressure_Tap ---
wp = cq.Workplane('XY').transformed(
    offset=(30.0, 0.0, 5.0),
    rotate=(0.0, 90.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(1.5).extrude(8.0)
result = result.cut(wp)

# --- part_7: Throat_Pressure_Tap ---
wp = cq.Workplane('XY').transformed(
    offset=(17.5, 0.0, 47.0),
    rotate=(0.0, -90.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(1.5).extrude(5.0)
result = result.cut(wp)

cq.exporters.export(result, 'venturi_nozzle.step')