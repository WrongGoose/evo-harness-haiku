"""unparsed_loop_position_verified_escape

Breaks a no-progress loop when reasoning is unparsed and the player position is unchanged across steps. Records the start position, presses each direction in turn (preferred direction first, then a fallback order), checks get_game_state after every press, and exits as soon as the position changes. Hard-capped at a fixed number of presses to avoid an endless loop. Returns the final position and whether it moved.

effectiveness: medium
"""
