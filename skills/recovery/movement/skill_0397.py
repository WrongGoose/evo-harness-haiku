"""unparsed_loop_direct_press_escape_pos_verified

Breaks a no-output / unparsed-reasoning tool loop by issuing explicit direct button presses with a readable reasoning string, checking player_position after each press, and stopping as soon as the position changes. Tries the requested direction first, then cycles through the other directions. Bounded so it cannot loop forever.

effectiveness: high
"""
