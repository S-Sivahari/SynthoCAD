import cadquery as cq
import math

# --- part_1: Panel Skin Sheet ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(-450.0, -300.0)
wp = wp.lineTo(450.0, -300.0)
wp = wp.lineTo(450.0, 300.0)
wp = wp.lineTo(-450.0, 300.0)
wp = wp.lineTo(-450.0, -300.0)
wp = wp.close()
wp = wp.extrude(0.8)
result = wp

# --- part_2: Wheel Arch Cut ---
wp = cq.Workplane('XY').transformed(
    offset=(450.0, 0.0, -0.1),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(330.0)
wp = wp.extrude(1.1)
result = result.cut(wp)

# --- part_3: Trunk Gutter Flange ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 600.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(-450.0, -9.0)
wp = wp.lineTo(450.0, -9.0)
wp = wp.lineTo(450.0, 9.0)
wp = wp.lineTo(-450.0, 9.0)
wp = wp.lineTo(-450.0, -9.0)
wp = wp.close()
wp = wp.extrude(12.0)
result = result.union(wp)

cq.exporters.export(result, 'quarter_panel_rear.step')