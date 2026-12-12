"""forced_direction_escape_verified_run

Forced stall breaker. Presses each candidate direction in order, checks player_position after every press, and stops at the first direction that changes position. Use when the agent has been at the same coords for several steps or its reasoning is garbled or stuck on map analysis. Returns whether it moved, the direction used, and the final position. Pass args['directions'] to override the default order.

effectiveness: high
"""
