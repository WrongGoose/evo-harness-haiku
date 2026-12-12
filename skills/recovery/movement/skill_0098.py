"""low_hp_heal_priority_no_loop

Guidance skill: if the same coordinates persist for 5+ consecutive steps with no position change, stop repeating the same press. Run verified_move_sweep_first_success, then route_around_ledge_bfs_verified toward the goal. Do not rely on reasoning text when it is unreadable; use get_map_data and get_game_state directly.

effectiveness: medium
"""
