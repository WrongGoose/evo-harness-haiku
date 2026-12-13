"""position_verified_walk_to_target

Walks the player toward a target [x,y] using direct press_buttons, verifying position after each press. Prefers the primary axis; after 2 consecutive no-movement presses it cycles through alternate directions. Bounded by max_steps and returns the final position and log.

effectiveness: high
"""
