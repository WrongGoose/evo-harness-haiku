"""same_position_loop_breaker_bounded_verified

Breaks a same-tile tool-call loop in the overworld. Presses B once to clear any hidden dialogue or menu, then cycles through directions, checking player_position after each press and stopping as soon as the position changes. Strictly bounded to avoid infinite loops. Returns whether movement succeeded and the position reached.

effectiveness: medium
"""
