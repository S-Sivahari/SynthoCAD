import cadquery as cq
import math

# --- part_1: Foam Absorber Block ---
wp = cq.Workplane('XY').transformed(
    offset=(0.0, 0.0, 0.0),
    rotate=(0.0, 0.0, 0.0)
)
wp = wp.moveTo(-550.0, -40.0)
wp = wp.lineTo(550.0, -40.0)
wp = wp.lineTo(550.0, 40.0)
wp = wp.lineTo(-550.0, 40.0)
wp = wp.lineTo(-550.0, -40.0)
wp = wp.close()
wp = wp.extrude(100.0)
result = wp

cq.exporters.export(result, 'impact_absorber_foam.step')