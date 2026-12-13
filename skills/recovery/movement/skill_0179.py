"""no_output_direct_walk_verified_bounded

Use when tool_calls return no usable output or the agent is re-reading the map without moving. Presses a direction via press_buttons, checks player_position after each press, stops as soon as the position changes, and is bounded by max_presses. Cycles through the given direction list so a blocked direction does not repeat forever.

effectiveness: high
"""
