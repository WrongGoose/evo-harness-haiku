"""no_idle_tool_call_guard

no_idle_tool_call_guard did not prevent a ~30-step run of empty tool_call responses at (17,12)/(17,11). Prefer skill_empty_toolcall_loop_breaker_bounded_press once the empty-response pattern appears for more than 3 steps.

effectiveness: low
"""
