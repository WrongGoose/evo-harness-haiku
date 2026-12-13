"""garbled_reasoning_same_tile_escape_verified

Breaks a same-tile stall when reasoning is garbled or the position is unchanged for many steps. Records the start position, then cycles through candidate directions, pressing one at a time and checking get_game_state after each press. It stops as soon as the player's coordinates change, and returns the result so the caller can re-plan a BFS route from the new tile. Bounded by max_tries to prevent infinite loops.

effectiveness: high
"""
