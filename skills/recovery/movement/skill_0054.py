"""no_idle_tool_call_guard

No-idle tool call guard. Did not break the Route22 loop at (3,10), where roughly 50 consecutive tool_calls steps produced no movement. Use forced_sweep_until_position_changes instead.

effectiveness: low
"""
