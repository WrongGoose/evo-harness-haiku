"""empty_toolcall_loop_breaker_bounded_press

Triggered when several consecutive steps show tool_calls with no usable reasoning and the same coordinates. Presses a bounded rotation of directions, checking the position after each press, and stops as soon as the position changes. Returns whether it moved and the final position so the caller can resume planning.

effectiveness: medium
"""
