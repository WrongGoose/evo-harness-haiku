"""verified_directional_walk_until_blocked

Presses one direction repeatedly, checking the coordinates after each press. Stops when the target coordinate is reached, when the tile is blocked twice in a row, or when max_steps is hit. Avoids idle tool-call loops by doing the whole walk in one skill run. Args: direction (default 'RIGHT'), target_x or target_y (optional), max_steps (default 30).

effectiveness: high
"""
