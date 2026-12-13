"""unparsed_loop_bounded_b_sweep_position_verify

Breaks an unparsed tool-call loop where the player position is unchanged across many steps. Each try presses B to clear any hidden dialogue, then presses a direction from a rotating set, and checks position and location after each press. It stops as soon as the position or location changes, or after max_tries attempts, and returns whether movement occurred.

effectiveness: high
"""
