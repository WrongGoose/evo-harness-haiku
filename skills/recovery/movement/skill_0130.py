"""bounded_sweep_until_position_changes

Cycles through a list of directions, pressing each one and checking get_game_state after every press. Stops as soon as the player position changes, or after max_tries presses. Returns whether movement occurred, the start and final positions, and the number of tries. Use when the agent is stalled on a blocked tile or is emitting tool calls with no output.

effectiveness: high
"""
