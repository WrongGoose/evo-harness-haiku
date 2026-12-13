"""bounded_row_walk_with_position_verify

Walks in a given direction one press at a time, checking the position after each press. If the position does not change, it tries a perpendicular sidestep and then returns to the main direction. Stops after max_steps or when the target coordinate is reached. Designed to break no-output tool loops on Route22 row 14 (blocked near x=17 and x=21).

effectiveness: high
"""
