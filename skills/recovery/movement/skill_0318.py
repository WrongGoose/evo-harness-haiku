"""bounded_dialogue_clear_then_direction_sweep_verified

When position is unchanged across consecutive tool responses with no reasoning output, press B to clear any hidden dialogue or menu, then sweep UP/DOWN/LEFT/RIGHT once each, checking player_position after every press. Stops as soon as the position changes. Bounded to a single pass so it cannot loop indefinitely.

effectiveness: medium
"""
