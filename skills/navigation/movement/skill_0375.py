"""npc_blocked_detour_bounded_verified

When an NPC or object blocks the route toward a target, try the preferred direction first, then perpendicular alternatives. Verify position after each press, exit dialogue with B if the context is dialogue, and stop after a bounded number of non-moving attempts so the agent does not loop on A.

effectiveness: medium
"""
