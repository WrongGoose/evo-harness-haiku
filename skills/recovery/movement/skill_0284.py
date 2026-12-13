"""same_position_loop_detector_escalate

If the position is unchanged for about 5 consecutive tool-call steps, stop issuing the same plan. First call get_map_data to inspect the grid and NPC objects, then choose a new target tile or a different route. If the reasoning output is unparsed, switch to the bounded position-verified loop breaker rather than repeating the prior plan.

effectiveness: medium
"""
