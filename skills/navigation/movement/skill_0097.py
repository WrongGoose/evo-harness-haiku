"""route_around_ledge_bfs_verified

Reads the map grid, treats args['blocked'] characters (default walls and ledge markers) as impassable, BFS-routes to args['target'] [x,y], then walks the path one step at a time, verifying each step by position. Aborts and returns the failing step on mismatch. Use when a direct path is blocked by a ledge row, as on Route22 row 13.

effectiveness: medium
"""
