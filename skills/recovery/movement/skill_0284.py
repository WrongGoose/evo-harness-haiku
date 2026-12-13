"""same_position_loop_detector_escalate

same_position_loop_detector_escalate flagged the repeated position at (17,10) and (18,10) for roughly 25 consecutive steps but did not trigger an escape. Detection without a forced committed move is insufficient. Pair it with a bounded move skill such as bounded_directional_walk_stall_exit.

effectiveness: low
"""
