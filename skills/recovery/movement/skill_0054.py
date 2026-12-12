"""no_idle_tool_call_guard

Did not prevent a roughly 40-step idle tool_call stall on Route22 (steps 6051-6100). The agent issued tool_calls with no usable reasoning and no movement. Prefer bounded_direction_press_verify_position_fallback.

effectiveness: low
"""
