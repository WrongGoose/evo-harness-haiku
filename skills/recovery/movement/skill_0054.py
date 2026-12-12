"""no_idle_tool_call_guard

no_idle_tool_call_guard did not prevent a roughly 50-step tool_call loop on Route22 with no movement. Prefer bounded_unstick_sweep_verified_exit, which exits on the first verified move.

effectiveness: low
"""
