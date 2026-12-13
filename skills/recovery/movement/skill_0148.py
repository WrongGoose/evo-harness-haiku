"""idle_tool_stall_bounded_sweep_verified

Breaks an idle tool_call loop where position does not change. Cycles through the given directions, pressing one button per try and checking get_game_state after each press. Stops on the first position change and returns moved status, start and end positions, and tries used. Hard-capped so it cannot loop indefinitely.

effectiveness: high
"""
