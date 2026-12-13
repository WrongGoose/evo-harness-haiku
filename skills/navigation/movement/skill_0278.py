"""blocked_by_npc_or_sign_reroute_check

Before repeating a blocked direction (e.g., 'private property' or NPC sign at a tile), check the map grid for alternative open neighbors and commit to one verified move instead of re-reasoning in a loop. Use get_map_data to find open adjacent tiles and returns the candidate list; the caller decides which to press.

effectiveness: medium
"""
