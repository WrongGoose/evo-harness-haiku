"""one_way_ledge_detour_rule

Ledges are one-way (jump-down only). When a ledge sits directly north of the player, do not try to walk UP through it. Step sideways one tile (LEFT or RIGHT), then go north on a tile whose row above is open. Decide the detour once from the map, then commit to pressing. Do not re-read the same rows repeatedly. If no open column is found within a few presses, use bounded_ledge_stall_breaker_verified.

effectiveness: medium
"""
