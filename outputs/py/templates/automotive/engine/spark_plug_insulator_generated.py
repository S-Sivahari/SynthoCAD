import cadquery as cq
import math

# --- part_1: Ceramic_Insulator ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(0.0, 0.0).circle(5.25)
wp = wp.extrude(55.0)
result = wp

cq.exporters.export(result, 'spark_plug_insulator.step')