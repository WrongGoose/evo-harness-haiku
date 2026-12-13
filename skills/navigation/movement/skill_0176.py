"""heal_first_when_critical_hp_route_to_center

When party HP is critical, stop and set the immediate goal to the nearest Pokemon Center before any other objective. Record the known route (Route22 north gate at (8,5) to Viridian) and commit to it. Do not spend more than a few steps reasoning about route ambiguity; execute the BFS route and verify position after each step.

effectiveness: medium
"""
