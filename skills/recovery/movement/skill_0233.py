"""stall_position_check_sweep_bounded

When the position has not changed across several tool calls, run a bounded direction sweep. Press each direction once, check the position after each press, and stop as soon as the position changes. Returns the moved flag and a log of attempts.

effectiveness: high
"""
