"""ledge_aware_bfs_walk_verified

ledge_aware_bfs_walk_verified did not resolve the Route22 one-way ledge stall (row 13). It should treat one-way ledge tiles as impassable from the south side and fall back to a lateral gap detour (see ledge_row_gap_detour_north) after two failed attempts.

effectiveness: low
"""
