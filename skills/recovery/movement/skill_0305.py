"""unparsed_stall_direct_north_walk_verified

Breaks an unparsed-response/no-output tool loop by bypassing reasoning and issuing direct press_buttons. Presses UP (the intended northward exit from ViridianCity), verifies position after each press, and falls back to a LEFT/RIGHT/DOWN sweep when blocked. Bounded by max_tries so it cannot loop forever.

effectiveness: medium
"""
