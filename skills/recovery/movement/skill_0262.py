"""break_unparsed_tool_loop_direct_press

When consecutive tool_calls produce unparsed or empty reasoning and the position does not change, stop calling the planner. Issue bounded direct press_buttons from a fixed sequence, checking position after each press, and stop as soon as the position changes.

effectiveness: high
"""
