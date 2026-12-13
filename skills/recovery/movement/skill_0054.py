"""no_idle_tool_call_guard

no_idle_tool_call_guard did not stop a ~25-step idle run at a single tile. Replace with a hard trigger: after 2 consecutive steps at the same coords with no press, run idle_tool_stall_forced_move_verified.

effectiveness: low
"""
