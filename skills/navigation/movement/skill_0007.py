"""bfs_walk_to_tile

Plans a shortest path from the current tile to a target (x,y) using the map grid, then walks it one step at a time, verifying coordinates after each step. Aborts if the position does not match the expected tile after a retry, so blocked moves and warps are detected instead of looping.

effectiveness: medium
"""
