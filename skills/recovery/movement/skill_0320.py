"""same_position_loop_bounded_escape_verified

Breaks a stall where the player's coordinates stay unchanged across many steps. Presses B once to clear any hidden dialogue or menu, then cycles through directions, checking position after each press, and stops once the position changes or the attempt cap is reached. Returns whether movement occurred and the final position.

effectiveness: high
"""
