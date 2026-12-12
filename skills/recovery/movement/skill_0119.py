"""direct_press_west_until_blocked_verified

Bypasses unreliable tool_calls responses by issuing press_buttons directly. Presses a direction, verifies the position changed after each press, and stops after max_presses or when the character is blocked for two consecutive presses. Returns the start and end positions and the number of moves made.

effectiveness: high
"""
