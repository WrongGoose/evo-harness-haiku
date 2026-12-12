"""no_idle_tool_call_guard

Anti-idle rule. If the last 3 steps produced no press_buttons call and the position is unchanged, the next action must be a press_buttons call with a direction chosen from the map (the open neighbor, or the forced_direction_cycle_until_moved skill). Repeated tool_calls with no press are not allowed.

effectiveness: high
"""
