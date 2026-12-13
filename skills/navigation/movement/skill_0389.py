"""npc_blocked_reroute_verified

When a move into an NPC-blocked or 'private property' tile fails, clear any open dialogue, then try the other three directions in a bounded order, each verified by a position change. Stops at the first direction that moves the player. Does not repeat the blocked direction.

effectiveness: medium
"""
