"""same_coord_unparsed_loop_direct_press_breaker

When the player's coordinates stay the same across several consecutive steps with no real action (unparsed tool_calls or re-reading the map), cycle through candidate directions with direct press_buttons, checking position after each press, and stop as soon as the position changes. Bounded to prevent infinite loops.

effectiveness: high
"""
