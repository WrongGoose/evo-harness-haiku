"""oscillation_detector_triggers_escape

Observes player position over a window without acting. If the agent has visited only 1-3 unique tiles across the window, it reports a stall so the caller can invoke stall_direct_press_escape_until_new_tile. Catches the back-and-forth pattern (22,10)<->(23,10) that the existing 'same location as 2 steps ago' warning did not stop.

effectiveness: medium
"""
