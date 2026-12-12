"""no_progress_loop_guard

Trigger when 3 or more consecutive steps show the same coordinates. Do not emit tool_calls with no action. Issue exactly one press_buttons call in a direction that has not been tried from this tile, then re-check position. Escalate to target_seek_blocked_memory_walk if the position is still unchanged after 2 presses.

effectiveness: medium
"""
