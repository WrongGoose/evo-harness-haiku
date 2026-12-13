"""no_output_bounded_press_breaker_verified

Breaks a no-output tool-call stall by directly pressing a cycle of directions, checking position after each press, and exiting as soon as the player position changes. Hard-bounded to avoid infinite loops.

effectiveness: high
"""
