"""unparsed_loop_position_verified_escape

Breaks an unparsed-reasoning or no-output tool loop by cycling through directions with a B press after each, checking the game state after each attempt, and stopping as soon as the player's position or location changes. Bounded by max_tries so it cannot run indefinitely.

effectiveness: medium
"""
