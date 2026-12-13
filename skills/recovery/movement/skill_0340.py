"""stall_detect_same_position_trigger

Trigger check. Reads the current position and location and compares them with the position from N steps earlier. If the position is unchanged over the window, it signals that the unparsed-loop escape should run. Intended to run before issuing more free-form actions.

effectiveness: medium
"""
