"""bounded_unparsed_stall_sweep_position_verify

When the agent is stuck on the same coordinate (unparsed or empty reasoning, repeated tool_calls with no movement), cycle through UP/RIGHT/DOWN/LEFT with a hard cap on attempts. Stop as soon as player_position changes. Returns moved flag and start/end positions so the caller can break out of the loop.

effectiveness: medium
"""
