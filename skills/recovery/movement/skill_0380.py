"""unparsed_stall_position_verified_escape_cycle

Deterministically escapes a stalled position when reasoning is unparsed or repeated. Cycles through preferred directions (default UP, LEFT, RIGHT, DOWN), presses one at a time, and checks get_game_state after each press. Exits as soon as the player position changes, or after a bounded number of tries. Does not depend on model reasoning.

effectiveness: medium
"""
