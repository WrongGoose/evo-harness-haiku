"""bfs_walk_to_target_verified_bounded

Computes a BFS path on the current map grid to args['x'], args['y'] and executes it one press at a time. It verifies position via get_game_state after each step and aborts after 2 consecutive non-moves or on a step cap. Use it when the agent is stuck in a no-output loop and has a known target tile such as a gate or route exit.

effectiveness: medium
"""
