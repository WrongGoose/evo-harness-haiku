"""bounded_direct_press_unstick_verified

Fallback for no-output or tool-call stalls where the player position does not change. Presses directions in a fixed rotation (default LEFT, UP, DOWN, RIGHT), checks get_game_state after each press, and stops as soon as the position changes or after max_tries. Returns whether it moved and the final position. Use args 'dirs' and 'max_tries' to override defaults.

effectiveness: high
"""
