"""walk_direction_verified_until_blocked

Presses a single direction repeatedly, verifying the player's position after each press via get_game_state. Stops after two consecutive non-moving presses (blocked) or after max_steps. Returns steps taken, final position, and whether it was blocked, so the caller can reroute instead of stalling.

effectiveness: high
"""
