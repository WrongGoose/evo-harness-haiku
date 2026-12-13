"""bounded_dialogue_clear_then_verified_direction_cycle

Breaks a no-output or blocked-tile stall with a hard step cap. It first presses B to clear any hidden dialogue or menu, then cycles UP/LEFT/RIGHT/DOWN one press at a time, checking player_position after each press and stopping as soon as the position changes. It returns the start and end positions and the directions tried, so the caller can decide the next step.

effectiveness: medium
"""
