"""row_east_walk_until_target_x

Walk east along the current row toward a target x coordinate using direct presses. After each press it verifies the position and stops early if the tile did not change, so a blocked tile cannot cause an unbounded loop. Use after a no-output streak is broken, or as the primary route walker on open rows.

effectiveness: medium
"""
