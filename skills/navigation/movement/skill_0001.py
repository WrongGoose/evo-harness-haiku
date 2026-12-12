"""walk_path_verified

walk_path_verified is reliable on straight paths, but coordinates reported after a warp (door entry) disagreed with the previous position (e.g. step 57 vs 58). Re-read game state after any door or warp before continuing the path.

effectiveness: medium
"""
