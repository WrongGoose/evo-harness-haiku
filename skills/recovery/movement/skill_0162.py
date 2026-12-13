"""bounded_unstick_sweep_stop_on_move

Press a bounded list of directions one at a time, verifying position via get_game_state after each press, and stop as soon as the player's position changes. Avoids reliance on the model's reasoning and avoids repeating a blocked direction (e.g., a ledge the preview misreports as walkable).

effectiveness: high
"""
