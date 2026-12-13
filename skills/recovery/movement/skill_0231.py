"""bounded_direct_press_position_escape

Breaks a no-output or blocked-tile stall by pressing directions directly via press_buttons, cycling through the given directions, and checking get_game_state after each press. Stops as soon as the player position changes or after max_attempts. Does not rely on tool_calls output.

effectiveness: high
"""
