"""ledge_one_way_no_reanalysis

Heuristic: ledge tiles (hop-down ledges) cannot be entered from below. If a move into a ledge tile fails twice, stop analyzing the map and move to a different adjacent walkable tile or a different route direction immediately. Avoid repeated map row-counting that consumes steps without moving.

effectiveness: high
"""
