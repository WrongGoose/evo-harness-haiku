"""bfs_route_to_target_then_walk

Compute a shortest walkable path from the current position to a target tile using get_map_data (grid characters treated as blocked for '#', bollards, and walls), then press one move per step while verifying position after each press. Aborts and returns the failing step if the position does not change, so the caller can invoke same_tile_forced_escape. Use instead of manually indexing map rows.

effectiveness: medium
"""
