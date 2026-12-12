"""no_idle_tool_call_guard

no_idle_tool_call_guard did not prevent a ~25-step idle tool_call loop at Route22 (2,15). Prefer invoking verified_directional_walk_stop_on_block or idle_stall_single_unstick_then_walk when the same coordinates repeat.

effectiveness: low
"""
