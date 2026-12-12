"""route22_west_gate_via_row_detour

Route22 west-gate detour via row 12/14. Failed in practice: the agent misread the ledge rows (row 13 is one-way downward), spent about 50 steps re-reading the map, and never found a route up to row 12. Do not rely on manual row counting here; prefer BFS with verified moves or a different route.

effectiveness: low
"""
