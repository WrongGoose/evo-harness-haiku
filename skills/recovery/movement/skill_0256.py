"""coord_stall_bounded_sweep_verified

Position-driven stall breaker. Records the current player position, then cycles through movement directions, pressing one at a time and checking get_game_state after each press. Stops as soon as the position changes or after max_tries. Does not depend on reasoning text, so it works when the agent's output is unparsed or garbled. Intended trigger: same coords for 3+ consecutive steps.

effectiveness: medium
"""
