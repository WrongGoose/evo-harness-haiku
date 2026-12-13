"""bounded_clear_and_unstick_verified_inline

Inline, bounded stall breaker for when the agent produces no usable reasoning and sits on the same tile. Presses B once to clear any hidden text box, then cycles UP/DOWN/LEFT/RIGHT, checking the player position after each press and stopping as soon as it changes. Capped at max_attempts to avoid infinite loops. Returns whether the position changed and the final position.

effectiveness: medium
"""
