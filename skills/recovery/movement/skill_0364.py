"""same_coord_loop_commit_direction_verified

Breaks a same-coordinate stall by pressing a direction and checking position after each press. It cycles through candidate directions (DOWN, LEFT, RIGHT, UP by default), stops as soon as the player position changes, and is bounded by max_tries. Use it when the same location repeats several steps with no progress, instead of re-deliberating about which direction is a 'trap'.

effectiveness: high
"""
