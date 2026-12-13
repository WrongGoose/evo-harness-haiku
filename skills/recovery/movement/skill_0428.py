"""bounded_position_verified_sweep_stop_on_move

When the agent stalls (unparsed tool responses or no movement), press a cycle of directions one at a time, checking get_game_state after each press. Stops as soon as the player's position changes, or after max_tries. Returns moved flag, start/end positions, and tries used so the caller can escalate or re-plan instead of looping.

effectiveness: high
"""
