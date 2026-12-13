"""viridian_private_property_reroute_note

Viridian City north path from (19,10) is blocked at (19,9) by a 'private property' NPC/sign dialogue. Do not repeat UP presses into that tile. Mark (19,9) as blocked and route via other openings (for example, left/west along row 10 and then north), using bfs_walk_with_blocked_memory with blocked=[[19,9]].

effectiveness: medium
"""
