"""same_position_stall_detector_bounded_sweep

Bounded, position-verified direction sweep for when the player has not moved across several tool calls (e.g., reasoning is garbled or the agent is looping). Tries each direction with a direct press, checks get_game_state after each press, and stops as soon as the position changes. Does not depend on parsing the agent's reasoning.

effectiveness: medium
"""
