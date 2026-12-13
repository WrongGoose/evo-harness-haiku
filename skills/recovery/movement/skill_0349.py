"""same_location_loop_detector_trigger

Trigger rule. If the last 8 or more steps share the same location and coordinates, and the reasoning is unparsed or empty, run stuck_position_breaker_bounded_escape once. If the position still has not changed after that, try a different direction set or re-query the agent with a short explicit instruction to move toward the next objective. Do not repeat the same no-op tool call.

effectiveness: high
"""
