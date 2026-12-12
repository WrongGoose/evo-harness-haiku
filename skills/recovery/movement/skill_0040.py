"""stall_direction_sweep_until_moved

When the player has not changed position for several turns, cycle through the four directions, pressing each once and checking for movement. Stops at the first direction that moves the player, or after max_attempts. Breaks the analysis-paralysis loop seen on Route22.

effectiveness: medium
"""
