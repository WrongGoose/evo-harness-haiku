"""stall_detect_reroute_after_npc_block

If coordinates have not changed across about 8 consecutive steps, stop repeating the same press and tool call. Run a single bounded sweep, then re-plan a route that avoids the tile occupied by the NPC (for example, detour one column left or right and go north). Only retry the original direction after position changes.

effectiveness: medium
"""
