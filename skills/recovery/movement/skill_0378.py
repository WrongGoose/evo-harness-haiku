"""bounded_idle_tool_loop_position_escape

Breaks an idle tool-call loop when reasoning is unparseable or the position is unchanged. Cycles through directions, pressing one at a time and checking get_game_state after each press, and stops as soon as the position changes. Bounded to max_tries so it cannot loop forever.

effectiveness: high
"""
