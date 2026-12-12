"""walk_direction_single_step_verified

Walks in one cardinal direction one tile per press, reading get_game_state after each press to verify the position changed. Stops when the target coordinate is reached, or after 3 consecutive non-moving presses (blocked or stalled). Use args: direction (RIGHT/LEFT/UP/DOWN), target_x, target_y (optional), max_steps (optional, default 40). Returns final position, moved_steps and stalls.

effectiveness: high
"""
