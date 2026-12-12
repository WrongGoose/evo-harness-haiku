"""forced_sweep_until_position_changes

Stall breaker for when the agent is idle or garbled and the position has not changed. Records the start position, then presses each direction in order (default RIGHT, UP, LEFT, DOWN) and checks the position after each press. Stops at the first direction that changes the position. Returns whether movement happened, the tried directions, and the final position. Use it whenever the same coords repeat for more than about 3 steps.

effectiveness: high
"""
