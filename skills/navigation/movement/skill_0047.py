"""walk_directions_verified_stop_on_block

Walks a list of directions one press at a time, comparing player_position before and after each press. Stops at the first press that does not change position, so a blocked tile ends the walk instead of producing repeated no-op presses. Returns the per-step log and final position.

effectiveness: high
"""
