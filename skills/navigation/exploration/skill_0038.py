"""route22_west_gate_via_row_detour

Route22 has wall segments near x=26-34 on rows 10-13 and blocks direct westward movement from (35,10)/(35,11). Use get_map_data to find a BFS path to the western gate (around x=8,y=5) that avoids wall tiles, then follow it with per-step position checks. Do not repeat LEFT presses at blocked tiles. If no path is found, fall back to stall_verified_direction_escape.

effectiveness: low
"""
