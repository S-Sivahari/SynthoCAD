import cadquery as cq
import math

# --- part_1: Hex Cap Body ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.center(0.0, 0.0).polygon(6, 31.17691453623979).center(-0.0, -0.0)
wp = wp.extrude(18.0)
result = wp

# --- part_2: Dome Top ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 18.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.transformed(rotate=(90, 0, 0))
wp = wp.moveTo(0.0, 0.0)
wp = wp.lineTo(13.5, 0.0)
wp = wp.lineTo(0.0, 8.0)
wp = wp.lineTo(0.0, 0.0)
wp = wp.close()
wp = wp.revolve(360.0, (0.0, 0.0, 0.0), (0.0, 1.0, 0.0))
result = result.union(wp)

# --- part_3: Thread Bore ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(10.65)
wp = wp.extrude(14.0)
result = result.cut(wp)

cq.exporters.export(result, 'pipe_cap_threaded.step')