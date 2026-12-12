"""stall_verified_direction_escape

When the same tile repeats for many steps, try directions in order and stop at the first one that actually changes the player's coordinates. Verifies each press through get_game_state instead of relying on reasoning. Returns the direction that moved and the attempts made.

effectiveness: medium
"""
