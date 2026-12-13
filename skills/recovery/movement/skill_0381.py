"""same_position_loop_breaker_dialogue_then_sweep

Breaks a no-progress loop where the player's coordinates stay unchanged across many steps. Cycles UP/RIGHT/DOWN/LEFT, checks position after each press, and presses B every full cycle to clear any hidden dialogue or menu. Returns whether the player moved and the final position so the caller can decide the next action. Bounded by max_tries.

effectiveness: medium
"""
