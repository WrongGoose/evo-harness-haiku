"""no_output_stall_detect_then_direct_press

Use when several consecutive tool_calls return no parsable output at the same coordinates. Stop issuing tool_calls and issue one direct press_buttons call toward a known-walkable direction, then verify position. Avoids endless unparsed tool_call loops.

effectiveness: medium
"""
