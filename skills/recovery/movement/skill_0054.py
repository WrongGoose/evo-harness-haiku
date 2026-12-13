"""no_idle_tool_call_guard

no_idle_tool_call_guard did not stop repeated tool calls with no output during a 50-step loop. It should trigger a bounded verified unstick routine, not just a warning.

effectiveness: low
"""
