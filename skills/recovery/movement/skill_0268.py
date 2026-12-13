"""bounded_position_change_escape_all_dirs

Breaks a no-progress loop where position is unchanged across many steps. Clears any open dialogue with B, then cycles UP/RIGHT/LEFT/DOWN with a hard cap, verifying position after each press and stopping on the first real move. Returns moved flag, origin, final position, and the directions tried so the caller can replan a route around the blocker.

effectiveness: high
"""
