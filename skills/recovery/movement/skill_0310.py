"""stall_loop_escalate_to_committed_move

When the loop warning fires for 3 or more consecutive steps at the same coordinates and the agent is producing no parsed output, stop re-planning. Pick one direction that the map data shows as open and call bounded_directional_walk_stall_exit for it. Do not re-check NPC positions again before the move.

effectiveness: medium
"""
