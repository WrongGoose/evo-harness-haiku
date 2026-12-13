"""no_idle_tool_call_guard

No-idle-tool-call guard. Hard trigger: after 2 consecutive steps at the same coords with empty tool_calls output, the next action must be a direct press_buttons (use skill_0113 / skill_0076 or direct_press_walk_verified). Do not keep issuing tool_calls. Route22 stall at (33,15)->(29,15) cost about 50 steps for 4 tiles.

effectiveness: high
"""
