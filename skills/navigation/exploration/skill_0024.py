"""route1_ledge_aware_north_walk

Route 1 has one-way ledges that can be jumped down but not climbed from below. Walk north along the open column (x=10 from y=35 to y=30 worked), then use get_map_data and BFS, treating ledge tiles as passable only in the downward direction. Avoid reasoning about the ASCII map by hand, since the agent spent about 10 steps looping at (10,30) and (9,28) doing that. Verify position after each segment.

effectiveness: medium
"""
