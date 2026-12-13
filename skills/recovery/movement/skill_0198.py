"""garbled_output_direct_press_sweep_verified

When reasoning output is malformed (e.g. raw object strings) or tool calls produce no movement, press directions directly with a plain-string reason. Tries each direction up to a bounded number of presses and stops as soon as the player position changes. Returns whether movement occurred, the start/end positions, and the directions tried.

effectiveness: high
"""
