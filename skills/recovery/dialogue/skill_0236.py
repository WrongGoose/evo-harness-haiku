"""viridian_pokecenter_low_hp_route_plan

When HP is critically low (e.g. 3/24), do not improvise steps. Check position with get_game_state, then walk toward the Pokemon Center at (23,25) using bounded_walk_path_position_verify_abort. If the walk aborts with no movement, call get_map_data to find an open route instead of repeating the same tool calls. Always emit a short reasoning line each step so stalls can be detected.

effectiveness: medium
"""
