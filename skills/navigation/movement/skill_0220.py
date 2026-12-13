"""minimize_idle_tool_calls_on_straight_walk

Guidance for straight-line travel: issue one press_buttons per tile with a brief reasoning line, and avoid repeated get_game_state or empty tool_calls between presses. Verify position only every few steps or when a press appears blocked. This cut the roughly 3 wasted calls per tile seen on Route 22 row 14.

effectiveness: medium
"""
