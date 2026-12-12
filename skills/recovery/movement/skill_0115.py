"""idle_steps_force_press_verified

Hard anti-idle breaker. Presses a sequence of directions, checking get_game_state after each press, and stops as soon as the player's position changes. Use when several consecutive steps produced no button press or the position is unchanged for many steps. Returns whether movement happened and which directions were tried.

effectiveness: high
"""
