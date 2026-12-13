"""unparsed_stall_bounded_direction_cycle_pos_exit

When reasoning is unparsed and the player's position has not changed across several steps, cycle through directions with a hard cap, checking position after each press and exiting as soon as the position changes. Use it to escape a repeated no-op tool-call loop without depending on the model's text output.

effectiveness: high
"""
