"""map_bfs_path_avoid_npc_tiles

Computes a shortest 4-directional path on the current map grid from the player to a target (x, y), treating NPC/wall/blocked glyphs as impassable. Returns the path as a list of direction strings for use with press_buttons. Use when a direct move is blocked by an NPC or trigger tile.

effectiveness: medium
"""
