"""bounded_face_npc_then_interact_verified

Breaks an unparsed/no-output stall next to an NPC. Presses the given direction up to max_attempts times, checking position after each press. If the player never moves (the NPC blocks the tile, so the press only turns the player to face it), presses A to talk. Returns the position log so the caller can verify.

effectiveness: medium
"""
