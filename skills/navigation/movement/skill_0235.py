"""bounded_walk_path_position_verify_abort

Walks a given list of single-button directions one step at a time, verifying player_position after each press. It aborts after max_fails consecutive non-moving presses, which prevents the no-output tool-call loop seen when the agent tried to walk to the Pokemon Center at low HP. Args: path (list of 'UP'/'DOWN'/'LEFT'/'RIGHT'), max_fails (default 3). Returns steps_moved, final_position, and aborted.

effectiveness: high
"""
