"""unparsed_tool_response_stall_detector

Detects a stall where the same location and coordinates persist across many steps with unparsed tool_calls responses. Returns the stall length so the caller can escalate to stall_unstick_direction_cycle_position_verified instead of issuing another tool call with no reasoning. Use when the same-position pattern exceeds about 5 steps.

effectiveness: medium
"""
