"""no_reasoning_forced_press_fallback

Demoted. A forced-press fallback during the Route22 stall did not break the loop on its own; the agent kept issuing tool_calls with no output for about 25 steps before a direct RIGHT press worked. Use bounded_direction_walk_verified_no_text instead.

effectiveness: low
"""
