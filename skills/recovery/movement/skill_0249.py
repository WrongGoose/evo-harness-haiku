"""bounded_direct_press_break_tool_loop_verified

Breaks a no-output tool_calls loop by directly pressing directions (no model reasoning needed) in a fixed cycle, up to 12 presses, stopping as soon as player_position changes. Use when recent steps show repeated tool_calls with unparsed reasoning and the same coords for 3+ steps.

effectiveness: high
"""
