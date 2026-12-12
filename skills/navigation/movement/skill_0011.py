"""verify_position_after_step

After each single directional press, re-read the game state and compare the player position to the expected tile. If unchanged, check whether dialogue is open (run clear_dialogue_before_move) before retrying, instead of assuming a wall. Resolves the position mismatch seen in the trace (state vs. believed coordinates).

effectiveness: medium
"""
