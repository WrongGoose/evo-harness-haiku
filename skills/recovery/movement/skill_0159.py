"""bounded_unstick_on_no_output_position_check

When the agent produces no usable action for several steps and position is unchanged, sweep the four directions once in a fixed order and stop at the first direction that changes position. Returns whether movement occurred and the start and end positions, so the caller can decide the next step without looping.

effectiveness: medium
"""
