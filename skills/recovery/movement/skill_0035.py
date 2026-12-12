"""same_tile_forced_escape

Executable recovery for when the player's coordinates have not changed across several actions. Sweeps directions, verifies whether each press actually changed position, and stops at the first real move. Intended to be called automatically once the same-coords pattern repeats (for example 5+ steps at one tile) and before any further manual reasoning.

effectiveness: high
"""
