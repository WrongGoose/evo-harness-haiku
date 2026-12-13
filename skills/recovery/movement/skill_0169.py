"""bounded_dir_sweep_verify_position_code

Code-level bounded sweep: press directions in order, checking get_game_state after each press, and stop as soon as the player position changes. Use when a direction is blocked, the response is empty or garbled, or the agent is stalled in place. Args: dirs (list), max_tries (int).

effectiveness: high
"""
