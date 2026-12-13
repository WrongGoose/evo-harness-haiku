"""direct_walk_bounded_position_verified

Breaks unparsed-response tool loops by issuing direct press_buttons in a fixed direction for a bounded number of steps, verifying position after each press, and returning how many presses actually moved the player. Use when reasoning is garbled or tool calls return no usable action.

effectiveness: high
"""
