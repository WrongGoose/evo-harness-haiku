"""unparsed_streak_direct_walk_until_moved

When the agent produces repeated unparsed or no-output tool calls while the position is unchanged, skip further reasoning and directly press a single direction until the player's position changes, with a hard cap on presses. Returns whether movement occurred and the new position. Intended for overworld walking along a route row, such as eastward along row 10 in Viridian City.

effectiveness: high
"""
