"""route22_bounded_sweep_until_moved

Press directions in a fixed cycle (DOWN, LEFT, RIGHT, UP by default), checking player_position after each press. Stops as soon as the position changes, or after max_tries. Returns the attempt log so the caller can re-plan from a known state instead of repeating the same tool call.

effectiveness: medium
"""
