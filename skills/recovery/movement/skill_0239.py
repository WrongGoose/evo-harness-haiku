"""no_movement_tool_stall_guard

When several consecutive steps produce tool_calls with no output and no position change, force a direct press_buttons in the agent's current intended direction, verify movement, and rotate directions if still stuck. Triggers after 3 no-movement steps instead of 12.

effectiveness: medium
"""
