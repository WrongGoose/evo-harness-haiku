"""exit_door_trap_via_known_north_gap

When the agent is re-entering the same building door (e.g., Viridian Nickname House at (21,9)) repeatedly, stop pressing UP into the door. Step left/away from the door tile first, then route to the north gap (x=18, y=0) with bounded_route_avoid_warp_to_target. Do not issue tool calls with no reasoning; emit one concrete press per step.

effectiveness: medium
"""
