"""unparsed_loop_bounded_sweep_exclude_blocked

Breaks a no-output/unparsed tool-response loop at a fixed position. Cycles through candidate directions (excluding a known-blocked one), presses each once, verifies position change via get_game_state, and stops as soon as the position changes or after a hard cap. Use when the same coordinates repeat for many steps with no valid reasoning.

effectiveness: high
"""
