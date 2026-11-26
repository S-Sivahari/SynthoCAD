import cadquery as cq
import math

# --- part_1: Main_Journal ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(28.5)
wp = wp.extrude(26.0)
result = wp

# --- part_2: Crank_Web ---
wp = cq.Workplane('XY').transformed(
    offset=(-30.0, -20.0, 26.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0)
wp = wp.lineTo(60.0, 0.0)
wp = wp.lineTo(60.0, 70.0)
wp = wp.lineTo(0.0, 70.0)
wp = wp.lineTo(0.0, 0.0)
wp = wp.close()
wp = wp.extrude(20.0)
result = result.union(wp)

# --- part_3: Crank_Pin ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 43.0, 46.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(25.0)
wp = wp.extrude(22.0)
result = result.union(wp)

# --- part_4: Crank_Web_2 ---
wp = cq.Workplane('XY').transformed(
    offset=(-30.0, -22.0, 68.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0)
wp = wp.lineTo(60.0, 0.0)
wp = wp.lineTo(60.0, 70.0)
wp = wp.lineTo(0.0, 70.0)
wp = wp.lineTo(0.0, 0.0)
wp = wp.close()
wp = wp.extrude(20.0)
result = result.union(wp)

cq.exporters.export(result, 'crankshaft_journal.step')