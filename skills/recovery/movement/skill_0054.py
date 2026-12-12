"""no_idle_tool_call_guard

no_idle_tool_call_guard is the right concept but was ineffective here: the agent made tool calls that produced no movement. Guard should also require a position change within 3 calls, not only a non-empty tool call.

effectiveness: medium
"""
