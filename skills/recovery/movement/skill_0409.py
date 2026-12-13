"""unparsed_stall_position_verified_escape_sweep

When output is unparsed or the position is unchanged across many steps, try each direction in turn (up to 3 presses each), verify position after every press, and stop as soon as the coordinates change. Returns whether movement succeeded and the final position.

effectiveness: medium
"""
