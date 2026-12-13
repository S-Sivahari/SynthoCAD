import cadquery as cq
import math

# --- part_1: Cable Tray U-Section ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0)
wp = wp.lineTo(40.0, 0.0)
wp = wp.lineTo(40.0, 25.0)
wp = wp.lineTo(37.5, 25.0)
wp = wp.lineTo(37.5, 2.5)
wp = wp.lineTo(2.5, 2.5)
wp = wp.lineTo(2.5, 25.0)
wp = wp.lineTo(0.0, 25.0)
wp = wp.lineTo(0.0, 0.0)
wp = wp.close()
wp = wp.extrude(400.0)
result = wp

# --- part_2: Lid Clip Hook Right ---
wp = cq.Workplane('XY').transformed(
    offset=(44.0, 1.25, 50.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(-4.0, -1.25)
wp = wp.lineTo(4.0, -1.25)
wp = wp.lineTo(4.0, 1.25)
wp = wp.lineTo(-4.0, 1.25)
wp = wp.lineTo(-4.0, -1.25)
wp = wp.close()
wp = wp.extrude(25.0)
result = result.union(wp)

# --- part_3: Lid Clip Hook Left ---
wp = cq.Workplane('XY').transformed(
    offset=(-4.0, 1.25, 50.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(-4.0, -1.25)
wp = wp.lineTo(4.0, -1.25)
wp = wp.lineTo(4.0, 1.25)
wp = wp.lineTo(-4.0, 1.25)
wp = wp.lineTo(-4.0, -1.25)
wp = wp.close()
wp = wp.extrude(25.0)
result = result.union(wp)

# --- part_4: Mounting Tab ---
wp = cq.Workplane('XY').transformed(
    offset=(20.0, -5.0, 100.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(-15.0, -5.0)
wp = wp.lineTo(15.0, -5.0)
wp = wp.lineTo(15.0, 5.0)
wp = wp.lineTo(-15.0, 5.0)
wp = wp.lineTo(-15.0, -5.0)
wp = wp.close()
wp = wp.extrude(3.0)
result = result.union(wp)

cq.exporters.export(result, 'wiring_channel.step')