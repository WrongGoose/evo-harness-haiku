"""same_location_loop_commit_direction_exit

When the agent detects it has returned to the same location and coordinates several times in a row (the 'possible loop' pattern), stop re-deciding and commit to one direction press sequence with a position check. Use this in towns or buildings when the next target direction is uncertain. Avoid repeated tool_calls that produce no movement.

effectiveness: medium
"""
