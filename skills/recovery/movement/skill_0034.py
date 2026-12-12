"""stall_loop_hard_limit

Hard limit did not enforce a stop. After about 10 identical-coordinate steps, the agent should abandon manual map reasoning and run same_tile_forced_escape, then bfs_route_to_target_then_walk toward the goal.

effectiveness: low
"""
