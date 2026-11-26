import cadquery as cq
import math

# --- part_1: Lower Floor Track ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(-20.0, -10.0)
wp = wp.lineTo(20.0, -10.0)
wp = wp.lineTo(20.0, 10.0)
wp = wp.lineTo(-20.0, 10.0)
wp = wp.lineTo(-20.0, -10.0)
wp = wp.close()
wp = wp.moveTo(-17.5, -7.5)
wp = wp.lineTo(17.5, -7.5)
wp = wp.lineTo(17.5, 7.5)
wp = wp.lineTo(-17.5, 7.5)
wp = wp.lineTo(-17.5, -7.5)
wp = wp.close()
wp = wp.extrude(280.0)
result = wp

# --- part_2: Upper Slider Channel ---
wp = cq.Workplane('XY').transformed(
    offset=(5.0, 20.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(-15.0, -9.0)
wp = wp.lineTo(15.0, -9.0)
wp = wp.lineTo(15.0, 9.0)
wp = wp.lineTo(-15.0, 9.0)
wp = wp.lineTo(-15.0, -9.0)
wp = wp.close()
wp = wp.moveTo(-12.5, -6.5)
wp = wp.lineTo(12.5, -6.5)
wp = wp.lineTo(12.5, 6.5)
wp = wp.lineTo(-12.5, 6.5)
wp = wp.lineTo(-12.5, -6.5)
wp = wp.close()
wp = wp.extrude(200.0)
result = result.union(wp)

cq.exporters.export(result, 'seat_slider_rail.step')