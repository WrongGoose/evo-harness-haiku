"""bfs_walk_with_blocked_memory

Bounded BFS walk to args['target'] ([x,y]). Each iteration re-reads the map and position. If a step does not change position, the intended tile is added to a blocked set, dialogue is closed with B, and the path is recomputed around it. Stops at arrival, no path, or max_steps. Use this when a direction press opens dialogue without moving, such as a private-property sign or NPC blocking a route.

effectiveness: medium
"""
