"""stall_same_tile_bounded_breaker_with_b_clear

Bounded stall breaker for when the player's position has not changed across many steps. Records the start position, then cycles through UP/RIGHT/DOWN/LEFT, interleaving B presses to clear any hidden dialogue or menu. After each press it re-reads position and exits as soon as the position changes. Hard cap of 16 presses so it cannot itself loop forever. Returns whether it moved and the final position.

effectiveness: medium
"""
