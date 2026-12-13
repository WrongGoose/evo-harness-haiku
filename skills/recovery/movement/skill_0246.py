"""unparsed_reasoning_position_stall_breaker

Breaks a no-progress loop when reasoning is unparsed or repeated and position is unchanged. Cycles through a direction order with a hard attempt cap and exits as soon as the coordinates change. Returns whether it moved.

effectiveness: medium
"""
