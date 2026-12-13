"""bounded_verified_direction_escape_stop_on_move

Try a fixed ordered list of directions, one press each, checking get_game_state after every press. Stops as soon as player_position changes, or after max_tries. Returns moved flag and the attempt log. Use when blocked or looping on the same tile instead of re-reading the map.

effectiveness: high
"""
