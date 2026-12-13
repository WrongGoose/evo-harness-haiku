"""target_directed_grid_step_with_position_verify

Given a target [x,y] in args, reads the map grid and tries the direction that reduces Manhattan distance to the target first, falling back to other directions. Each press is verified by position change, and the loop is bounded. Avoids guessing from tile glyphs that the agent misread.

effectiveness: medium
"""
