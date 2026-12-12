"""no_idle_tool_call_guard

Idle tool-call guard did not prevent roughly 15 consecutive no-press steps at Route22 (16,8). Prefer skill_idle_loop_forced_direction_breaker when coords are unchanged for several steps.

effectiveness: low
"""
