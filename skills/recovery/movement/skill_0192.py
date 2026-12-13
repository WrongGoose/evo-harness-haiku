"""direct_press_until_position_changes_bounded

Directly presses one direction via press_buttons with a plain-string reasoning, checking get_game_state after each press. Stops as soon as the position changes or after max_tries. Bypasses the tool_calls path that caused the no-op stall.

effectiveness: high
"""
