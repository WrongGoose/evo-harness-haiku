"""unparsed_tool_loop_position_verified_press_sweep

Breaks a no-output tool_calls loop by pressing directions directly. Presses one direction at a time, clears any dialogue with A, and stops as soon as the player's position changes. Bounded by max_tries so it cannot run indefinitely.

effectiveness: high
"""
