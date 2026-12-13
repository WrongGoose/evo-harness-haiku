"""no_output_stall_escalate_to_planned_route

When three or more consecutive tool_calls return no usable action, or the same coordinates repeat for more than 5 steps, stop re-reading the screenshot or map text. Call viridian_ledge_aware_bfs_to_target (or an equivalent BFS on get_map_data) toward the next waypoint, and cap the attempt at about 40 presses. Do not probe single neighboring tiles repeatedly.

effectiveness: medium
"""
