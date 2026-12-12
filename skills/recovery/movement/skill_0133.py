"""low_hp_route22_left_walk_with_idle_cap

When HP is low and the agent is walking west on Route22 with repeated idle tool responses, take the bounded verified walk one tile at a time, not a long blind LEFT sequence. If a tile fails after the attempt cap, switch to a perpendicular direction sweep, and do not keep issuing no-output tool calls on the same tile.

effectiveness: medium
"""
