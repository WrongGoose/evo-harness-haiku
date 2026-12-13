"""stall_detect_then_bounded_unstick

Checks whether the player has stayed on the same tile across several consecutive calls. If so, it first presses B to clear any hidden dialogue, then runs a bounded position-verified unstick sweep. Use when the location and coords repeat for many steps.

effectiveness: medium
"""
