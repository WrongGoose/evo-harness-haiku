"""bounded_npc_block_escape_rotate_dirs_verified

When the player is stuck on the same tile with no coordinate change (e.g., NPCs blocking a passage), rotate through directions with position verification and periodic B presses to clear dialogue. Stops after a bounded number of tries and returns the log so the caller can escalate to an alternate route.

effectiveness: medium
"""
