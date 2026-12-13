"""replan_route_after_blocked_tile

When a direction is blocked at the same tile repeatedly, stop repeating it. Read the map grid, then pick a different open neighbor tile (not the blocked one) and step toward the target column or row. Use after bounded_position_change_escape_all_dirs reports the tile is stuck, instead of retrying the same UP press.

effectiveness: medium
"""
