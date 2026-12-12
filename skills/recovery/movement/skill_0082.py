"""no_reasoning_tool_call_wasted_turn_guard

If a turn returns a tool_call with no usable reasoning and the position is unchanged for 3 or more consecutive turns, immediately issue one concrete press from the verified sweep list instead of another analysis-only turn.

effectiveness: high
"""
