"""directed_walk_to_target_verified

Walks toward a target tile (target_x, target_y) one step at a time, re-reading the game state after each press to verify position. Moves horizontally first, then vertically. If a move fails to change position, it sidesteps perpendicular to the blocked direction, and it stops after max_steps or 3 consecutive failed moves. Returns final position, whether the target was reached, and step count. Use for straight-line travel along routes such as Route 22 row 14 with no tool-call overhead.

effectiveness: high
"""
