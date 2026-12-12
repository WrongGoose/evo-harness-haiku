"""ledge_aware_bfs_walk_verified

Plans a shortest path on the current map grid to args x,y with one-way ledge handling (ledge cells may only be entered moving DOWN). Walks the path one press at a time, verifying the player's position after each press, and stops on mismatch so the caller can re-plan. Args: x, y (goal), optional blocked (string of impassable chars, default '#'), ledges (string of one-way ledge chars, default empty), max_steps (default 200). Note: a real ledge hop moves the player 2 tiles, so a position mismatch after a DOWN press over a ledge is reported as a failure and must be re-planned from the new position.

effectiveness: high
"""
