"""viridian_north_exit_bounded_escape_verified

Bounded, position-verified escape for when the agent is stuck on a tile with no reasoning output (e.g., ResponseAdapter repr garbage) and repeated presses do not change position. Tries preferred directions (UP first, then LEFT/RIGHT, then DOWN as fallback), checks get_game_state after each press, and stops as soon as the player has moved at least 2 tiles from the stuck tile. Uses a hard cap on presses to avoid infinite loops.

effectiveness: medium
"""
