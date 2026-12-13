"""idle_tool_stall_forced_move_verified

When the agent is idle (tool_calls with no press) or repeatedly at the same tile, presses the preferred direction, then cycles the other directions, checking player_position after each press. Stops on the first actual movement. Use args['target_dir'] to prefer a direction (e.g. 'LEFT' toward the goal).

effectiveness: high
"""
