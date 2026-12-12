"""no_idle_tool_call_guard

no_idle_tool_call_guard did not stop roughly 50 consecutive idle tool_calls on Route22. Replace with a hard cap: after 2 idle tool_calls, immediately run bounded_direction_sweep_until_moved_inline.

effectiveness: low
"""
