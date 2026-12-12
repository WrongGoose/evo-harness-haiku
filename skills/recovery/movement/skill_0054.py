"""no_idle_tool_call_guard

no_idle_tool_call_guard did not fire during a 50-step stall in which tool_calls produced no movement. It should trigger after about 3 unchanged-position steps and call verified_direction_sweep_until_moved rather than relying on reasoning.

effectiveness: low
"""
