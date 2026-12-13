"""empty_response_streak_breaker

When several consecutive steps return tool_calls with no readable reasoning and the position is unchanged, stop waiting for output. Send one direct press in the direction of the current route target, then verify position. Repeat with a bounded count and escalate to a different route if still stuck.

effectiveness: medium
"""
