"""same_position_no_action_forced_press_breaker

Breaks no-output tool loops where the player position is unchanged and no press_buttons was issued. Forces bounded direction presses in a fixed rotation, verifying position after each press, and stops as soon as the position changes. Intended to fire after roughly 3 consecutive non-press steps at the same coordinates.

effectiveness: high
"""
