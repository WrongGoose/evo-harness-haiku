"""npc_blocked_route_sidestep_verified

When the player is stuck at the same tile with NPCs blocking the route (e.g. Viridian City north exit at (18,10)/(18,11)), clear any dialogue with B, then try bounded single-step sidesteps (LEFT, RIGHT, then DOWN, then UP) with position verification after each press. Stops as soon as the position changes, with a hard cap on total presses to avoid loops.

effectiveness: medium
"""
