import cadquery as cq
import math

# --- part_1: Hex Body ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(-9.5, -9.5)
wp = wp.lineTo(9.5, -9.5)
wp = wp.lineTo(9.5, 9.5)
wp = wp.lineTo(-9.5, 9.5)
wp = wp.lineTo(-9.5, -9.5)
wp = wp.close()
wp = wp.extrude(10.0)
result = wp

# --- part_2: Threaded Tail ---
wp = cq.Workplane('XY').transformed(
    offset=(-8.0, -8.0, -12.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(8.0)
wp = wp.extrude(12.0)
result = result.union(wp)

# --- part_3: Barb Shank ---
wp = cq.Workplane('XY').transformed(
    offset=(-6.0, -6.0, 10.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(6.0)
wp = wp.extrude(30.0)
result = result.union(wp)

# --- part_4: Barb Ridge 1 ---
wp = cq.Workplane('XY').transformed(
    offset=(-7.25, -7.25, 14.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(7.25)
wp = wp.extrude(2.0)
result = result.union(wp)

# --- part_5: Barb Ridge 2 ---
wp = cq.Workplane('XY').transformed(
    offset=(-7.25, -7.25, 22.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(7.25)
wp = wp.extrude(2.0)
result = result.union(wp)

# --- part_6: Barb Ridge 3 ---
wp = cq.Workplane('XY').transformed(
    offset=(-7.25, -7.25, 30.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(7.25)
wp = wp.extrude(2.0)
result = result.union(wp)

cq.exporters.export(result, 'hose_barb_straight.step')