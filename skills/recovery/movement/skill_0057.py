"""forced_move_guard_verified

Anti-idle guard for when the agent is stalled or producing garbled responses. Cycles through candidate directions, presses each one, and checks player_position after every press. Stops as soon as the position changes, or after max_attempts. Returns the moved flag, positions, and a log so the planner can resume from a verified state.

effectiveness: high
"""
