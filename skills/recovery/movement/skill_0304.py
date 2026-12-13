"""same_tile_oscillation_commit_route

Detect when the agent alternates between two or three tiles for more than about 6 steps (e.g., (17,10)<->(18,10)). Stop re-planning the blocked direction, record the blocked tile(s) as impassable, and commit to a different waypoint or route via navigate_bfs with those tiles excluded. Do not issue more single-step probes toward the same blocked neighbor.

effectiveness: medium
"""
