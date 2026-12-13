"""bounded_target_walk_position_verified

Walks toward a target (x,y) in bounded steps. Each step re-reads position and presses one direction. If a press does not change position, it tries a perpendicular direction. Stops on arrival or when max_steps is reached. Use args target_x, target_y, max_steps. Avoids no-output idle loops by making a single bounded action per iteration.

effectiveness: medium
"""
