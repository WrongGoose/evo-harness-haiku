"""no_idle_tool_call_guard

no_idle_tool_call_guard did not prevent a roughly 50-step stall of empty tool_calls in ViridianCity and the Pokecenter. Prefer skill bounded_verified_walk_sequence, which bounds each step and checks position.

effectiveness: low
"""
