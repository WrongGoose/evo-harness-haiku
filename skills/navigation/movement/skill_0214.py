"""bounded_row_walk_with_position_verify

bounded_row_walk_with_position_verify. Observed to stall when the agent issued repeated tool_calls with no output. Prefer skill bounded_directional_walk_verified_stop_on_block once the stall is detected, since it issues direct press_buttons calls and verifies position every step.

effectiveness: medium
"""
