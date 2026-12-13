"""unparsed_stall_clear_then_direction_escape_verified

Breaks a no-output/unparsed-response stall at a fixed coordinate. Presses B once to clear any hidden dialogue or menu, then cycles through directions with a bounded attempt count, checking player_position after each press and exiting as soon as the position changes. Returns the start position, the directions tried, and whether movement occurred so the caller can decide the next step.

effectiveness: high
"""
