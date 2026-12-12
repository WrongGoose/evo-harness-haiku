"""verified_direction_sweep_until_moved

Bounded recovery for a stalled overworld position. Cycles through candidate directions, presses each one, and checks get_game_state after each press. Stops as soon as player_position changes, or after max_tries. Returns whether movement occurred and the directions tried. Use when the position is unchanged for several steps and tool calls are not producing movement.

effectiveness: high
"""
