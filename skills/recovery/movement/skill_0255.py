"""no_output_stall_alternating_press_verified

Breaks a no-output tool loop in the overworld by alternating a direction press with a B press, and checks the position after each press. It stops once the position changes, so it does not repeat a blocked move. Use when several steps pass with unparsed reasoning and the coordinates do not change.

effectiveness: medium
"""
