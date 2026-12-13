"""unparsed_tool_loop_direct_press_until_moved

When responses are unparsed (ResponseAdapter objects) and the position is stuck, skip tool_calls and press a fixed direction directly, checking coordinates after each press. Stops once the position changes or the step budget runs out.

effectiveness: high
"""
