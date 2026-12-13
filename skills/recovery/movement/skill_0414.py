"""stall_detector_forced_press_after_n_nonmoving_steps

Detects when the player position has not changed over several consecutive steps (tool-call-only or unparsed outputs) and forces a verified single press in a direction that has not recently been tried at this tile. Bounded by max_attempts so it cannot loop forever.

effectiveness: medium
"""
