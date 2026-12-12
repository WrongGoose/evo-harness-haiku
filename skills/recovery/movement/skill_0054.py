"""no_idle_tool_call_guard

Did not prevent a ~37-step no-op tool_call loop at Route22 (4,14). Use idle_tool_call_forced_press_after_three instead, which forces a direct press after a few non-moving checks.

effectiveness: low
"""
