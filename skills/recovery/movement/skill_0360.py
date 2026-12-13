"""position_stall_bounded_escape_verified

Deterministic, reasoning-independent escape for when the agent is stuck on the same tile with unparsed or empty responses. Cycles LEFT/RIGHT/UP/DOWN presses, checks player_position after each press, and stops as soon as the position changes. Bounded by max_attempts so it cannot loop forever. Returns whether it moved, the start and end positions, and the attempt count.

effectiveness: medium
"""
