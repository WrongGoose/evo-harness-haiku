"""same_position_stall_direct_press_until_moved

Breaks a no-output or unparsed-reasoning stall when the player position has not changed. Cycles through directions with direct press_buttons calls, checks position after each press, and exits as soon as the position changes. Hard-bounded to avoid infinite loops. Use when the same coordinates appear for 3+ consecutive steps.

effectiveness: high
"""
