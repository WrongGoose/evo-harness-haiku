"""bounded_ledge_stall_breaker_verified

Breaks a no-progress stall at a blocked tile (such as a one-way ledge). It records the start position, cycles through directions with a press and a state check after each press, and exits as soon as the position changes. It is bounded to avoid infinite loops. Use it when the position is unchanged for several steps.

effectiveness: high
"""
