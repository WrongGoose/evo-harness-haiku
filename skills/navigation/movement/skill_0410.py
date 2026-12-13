"""npc_blocked_route_detour_check

When an NPC occupies the next tile on the planned route (for example, a blocker in ViridianCity at (17,9)), do not repeat the same UP press. Check the map grid for an adjacent open tile, step sideways once, then retry the route. Stop after a bounded number of attempts and report the blocker so a different route can be chosen.

effectiveness: medium
"""
