"""no_idle_tool_call_guard

no_idle_tool_call_guard did not stop a roughly 50-step no-output tool_call loop in Viridian City (steps 11251-11300). Pair it with bounded_walk_path_position_verify_abort so repeated non-moving calls abort.

effectiveness: low
"""
