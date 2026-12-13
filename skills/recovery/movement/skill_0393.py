"""same_tile_stall_bounded_dir_sweep_pos_verify

When the player position has not changed across several consecutive tool calls (same-tile stall, e.g. blocked by an NPC or wall with no visible reasoning), press each direction once, verify the position via get_game_state after each press, and stop at the first tile change. Returns whether movement happened and which directions were tried, so the caller can escalate to a different route or heal/dialogue handling.

effectiveness: high
"""
