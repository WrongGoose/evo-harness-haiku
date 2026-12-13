"""bounded_axis_walk_verified

Walks in one direction toward a target coordinate. After every press it re-reads the position and stops when the target is reached, when two consecutive presses fail to move the player, or when max_steps is hit. Use it for straight corridors and rows, such as Route22 row 14, to avoid idle tool-call loops.

effectiveness: high
"""
