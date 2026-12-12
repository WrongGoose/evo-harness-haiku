"""bounded_direction_sweep_verify_move

Press directions in a fixed cycle (default UP, LEFT, RIGHT, DOWN), checking player_position after each press. Stops as soon as the position changes or after max_tries presses. Returns whether the agent moved, the final position, and a per-press log. Use when the agent is stuck on the same tile or the reasoning is garbled.

effectiveness: medium
"""
