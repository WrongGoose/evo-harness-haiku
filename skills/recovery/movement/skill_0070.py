"""stall_detect_then_sweep_immediate

Trigger rule: if the coordinates are identical for 5 or more consecutive steps with no dialogue or battle context, stop planning and immediately run verified_sweep_stop_on_first_move. Do not re-derive the map or the route to a destination until the sweep has produced a position change. Once the player has moved, resume normal navigation toward the healing target.

effectiveness: medium
"""
