"""ledge_stall_direction_escape_verified

When the player is stuck against a one-way ledge (repeated UP/DOWN presses with no coordinate change), tries alternate directions in order, verifying position after each press, and stops at the first direction that actually moves the player. Use it after 2 failed presses in the same direction; never press the same blocked direction again.

effectiveness: medium
"""
