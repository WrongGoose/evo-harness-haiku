"""bounded_verified_sweep_break_pos_loop

Breaks a no-progress loop when position is unchanged across many steps. Presses B once to clear any hidden dialogue, then tries each direction in order and verifies via get_game_state whether the player position changed. Stops on the first confirmed move. Returns moved flag, tried directions, and new position.

effectiveness: medium
"""
