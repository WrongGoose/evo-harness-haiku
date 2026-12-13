"""verified_single_unstick_first_move

Bounded unstick: try LEFT, DOWN, RIGHT, UP in order, checking position after each press, and stop at the first press that changes position. Returns the direction that moved, or None if all four failed. Use when a tool-call loop produces no movement.

effectiveness: medium
"""
