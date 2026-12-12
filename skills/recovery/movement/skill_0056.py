"""stuck_map_analysis_cap

Guard against analysis paralysis. If the agent has spent more than 2 steps reading map rows or checking walls at the same coords without a position change, it must immediately run forced_direction_escape_verified_run or take the next untried direction. It must not reason about the map again before acting.

effectiveness: high
"""
