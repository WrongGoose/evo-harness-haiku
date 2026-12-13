"""no_output_position_stall_breaker_bounded

Triggered when the same coordinates repeat across many steps with no usable reasoning or button output. Presses directions in a fixed cycle, verifies position or location change after each press, and stops as soon as the player has moved. Bounded by max_tries to avoid infinite loops.

effectiveness: medium
"""
