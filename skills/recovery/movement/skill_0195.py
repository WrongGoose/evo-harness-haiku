"""ledge_blocked_direction_switch_verified

Bounded attempt to move in a preferred direction. After each press, verify the player position. If a direction fails twice without position change, it is marked blocked and the next direction is tried. Stops once the position changes or the attempt budget is spent. Prevents endless retries against one-way ledges.

effectiveness: high
"""
