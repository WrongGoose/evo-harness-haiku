"""unparsed_reasoning_stall_position_log_then_act

When reasoning output is unparsed and the same coordinates repeat for many steps, stop issuing the same tool call. Read the current state, clear dialogue, and take one concrete movement toward a different goal (e.g. toward Viridian Forest/Pewter route) before resuming. This avoids endless repeated tool_calls at one tile.

effectiveness: medium
"""
