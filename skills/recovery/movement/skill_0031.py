"""stall_escape_try_all_directions

Use when the last move did not change position. Tries each of UP/DOWN/LEFT/RIGHT once, stops at the first direction that moves the player, and returns the direction used with the new position. If none moves, it reports the player as boxed in so the caller can switch to dialogue handling or a different route.

effectiveness: medium
"""
