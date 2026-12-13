"""bounded_direct_press_cycle_until_moved_verified

Breaks a no-output / unparsed tool-call loop by issuing direct button presses (cycling through a direction list) and checking get_game_state after each press. Stops as soon as player_position changes, or after max_tries. Returns moved flag, start/end positions and press count so the caller can decide the next step.

effectiveness: high
"""
