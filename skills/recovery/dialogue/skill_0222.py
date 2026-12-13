"""low_hp_stall_heal_first_then_reroute

When HP is critically low (for example 3/24) and the agent is stuck in a no-output or oscillating loop on a route, stop forward progress. Retreat toward the nearest Pokecenter before resuming the route, and avoid repeated left/right presses that burn steps without progress.

effectiveness: high
"""
