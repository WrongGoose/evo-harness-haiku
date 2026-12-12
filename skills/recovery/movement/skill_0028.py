"""no_move_direction_cycle_escape

When the player's position does not change after a movement press, try each direction in turn, checking position after each press. If every direction is blocked, press B then A to clear any hidden text or prompt and retry. Returns which direction moved the player, or reports failure so the caller can switch strategy.

effectiveness: medium
"""
