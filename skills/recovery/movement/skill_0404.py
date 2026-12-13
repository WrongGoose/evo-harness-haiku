"""unparsed_stall_bounded_direction_escape_pos_verified

When the agent is stuck at the same coordinates across many steps with unparsed or empty output, dismiss any hidden dialogue with B, then cycle through a list of directions one press at a time. After each press, re-read the position and stop as soon as the position changes. Hard-capped at max_presses so it cannot loop indefinitely.

effectiveness: high
"""
