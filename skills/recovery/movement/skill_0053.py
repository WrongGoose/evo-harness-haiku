"""forced_direction_cycle_until_moved

Deterministic stall breaker. Records the current position, then presses directions in order (default LEFT, DOWN, RIGHT, UP) one at a time, checking the position after each press. Stops as soon as the position changes. Use when the agent is idle or stuck on one tile and the preview shows the intended direction blocked. Returns which direction moved and the trial log.

effectiveness: high
"""
