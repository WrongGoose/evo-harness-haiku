"""bounded_position_verified_escape_sweep

Cycles through a list of directions, pressing one at a time, and stops as soon as the player's coordinates change. Bounded by max_tries so it cannot loop forever. Returns whether movement occurred and the final position. Intended for unparsed or no-output stalls where the agent is stuck against an NPC or fence.

effectiveness: medium
"""
