"""no_idle_tool_call_guard

no_idle_tool_call_guard. Did not prevent a roughly 20-step no-output tool_calls loop at ViridianCity [1,17] and [2,17]. Trigger earlier, after about 3 consecutive no-position-change tool_calls, and switch to direct press_buttons.

effectiveness: medium
"""
