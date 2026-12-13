"""stall_loop_hard_exit_on_repeated_location

Detects when the agent has remained on the same coordinates for many consecutive steps and returns a hard-stop signal instead of issuing another press. Used to break out of Pokemon Center or indoor loops where presses do not change position and reasoning is garbled.

effectiveness: medium
"""
