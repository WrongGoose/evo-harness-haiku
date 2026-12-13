"""same_tile_loop_breaker_bounded_verified

Breaks a stuck loop where position is unchanged for many steps with no meaningful output. Presses B once to clear any hidden dialogue or menu, then cycles UP/RIGHT/DOWN/LEFT, verifying position after each press and stopping as soon as the tile changes. Bounded by max_attempts and returns a log for diagnosis. Intended for use when the same-location pattern warning fires 5+ times.

effectiveness: medium
"""
