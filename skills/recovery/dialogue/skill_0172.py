"""heal_then_route_north_pokecenter

When HP is critical (3/24 or lower) with no potions known, stop walking and open the START menu once to check the bag for Potions. If none exist, record the blocker: one-way ledges at row 13 block upward movement, so the route to Viridian must use a walkable column found with get_map_data and BFS. Commit to that path instead of re-deliberating each step.

effectiveness: medium
"""
