"""stall_detector_same_tile_escalate

Detection rule: if get_game_state reports the same coordinates for 5 or more consecutive steps with no dialogue active, treat it as a stall. Do not issue more route reasoning from that tile. Run same_tile_stall_bounded_dir_sweep_pos_verify once; if it still has not moved, choose a route from a different start tile or a different target (e.g. go around via another path) instead of repeating the same tool call.

effectiveness: medium
"""
