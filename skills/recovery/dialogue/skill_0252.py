"""unparsed_response_streak_detector_escalate

Detects a long run of tool_calls steps with no position change and no readable reasoning (over 8 consecutive steps). It should then escalate to the code-level direct press breaker instead of issuing more tool_calls. Prevents the 40+ step stalls seen in ViridianCity.

effectiveness: medium
"""
