"""same_position_unparsed_loop_breaker_b_then_dirs

Breaks an unparsed-response tool loop where the player position is unchanged across many steps. Presses B first to close any menu or dialogue, then tries UP/DOWN/LEFT/RIGHT, stopping as soon as the coordinates change. Returns whether it moved, the attempted buttons, and the final position. Bounded to one pass of 5 presses.

effectiveness: medium
"""
