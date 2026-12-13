"""viridian_ledge_aware_bfs_to_target

Plans a shortest path on the get_map_data grid to args['target'] ([x,y], default north exit [19,0]). Treats '↓' tiles as one-way (enterable only moving DOWN) and blocks wall-like glyphs. Presses one step at a time, re-reads the player position, and marks a tile as blocked if the position did not change. Bounded by args['max_steps'] (default 40). Intended to replace ad-hoc probing when the agent is stuck near ledges.

effectiveness: medium
"""
