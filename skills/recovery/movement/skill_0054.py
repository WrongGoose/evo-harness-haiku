"""no_idle_tool_call_guard

No-idle tool call guard. Needs a hard cap: if tool_calls yield no state change for more than 3 consecutive steps, switch to a direct press_buttons action such as A or the battle run sequence.

effectiveness: medium
"""
