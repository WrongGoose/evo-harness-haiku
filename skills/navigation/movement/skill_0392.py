"""npc_blocked_detour_west_then_north_verified

When a single NPC blocks the northward column in a town (as at Viridian City (17,9)), try side-stepping one tile west or east, then re-attempt north. Each step is verified by position. Stops after a bounded number of tries and returns the final position so the caller can choose another route.

effectiveness: medium
"""
