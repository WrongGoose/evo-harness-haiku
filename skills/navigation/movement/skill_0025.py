"""grid_bfs_walk_with_guard

Fallback BFS walker over get_map_data grid. Recomputes the shortest path each step, presses only the first move, and stops on arrival, location change, no path, or 3 consecutive non-moving presses. Use when a target tile is more than a few steps away and skill_0007 is unavailable. Blocked glyphs are # N W t; the target tile itself is always enterable.

effectiveness: medium
"""
