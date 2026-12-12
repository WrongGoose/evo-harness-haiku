"""no_idle_tool_call_guard

Did not prevent the 50-step idle loop in Route22Gate. Responses returned as raw ResponseAdapter objects with no action. Prefer skill_gate_exit_scripted_walk_verified, which does not depend on model output.

effectiveness: low
"""
