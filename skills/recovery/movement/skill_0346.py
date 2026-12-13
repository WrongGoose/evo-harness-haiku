"""same_coord_stall_dialogue_clear_then_direction_escape

Breaks a same-coordinate stall loop (position unchanged across many steps, possibly with unparsed output). Presses B once to clear any hidden dialogue or menu, then tries each cardinal direction twice, checking the position after each attempt and stopping as soon as the player has moved. Returns whether movement happened, the start and end positions, and the directions tried.

effectiveness: medium
"""
