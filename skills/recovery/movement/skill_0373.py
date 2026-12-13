"""unparsed_loop_clear_dialog_and_escape_verified

Breaks an unparsed-response tool loop near an NPC. Presses B to clear any dialog, then tries each direction in order and stops as soon as the player position changes. Bounded to a fixed number of attempts and returns the outcome for the caller to act on.

effectiveness: medium
"""
