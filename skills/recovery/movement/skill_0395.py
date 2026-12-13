"""viridian_same_tile_stall_bounded_escape_verified

When the player is stuck on the same tile for many steps (e.g. ViridianCity [17,10] with unparsed reasoning), clear any dialogue with B/A, then try each direction once, verifying position after each press. Stops as soon as position changes. Bounded to two cycles so it cannot loop forever.

effectiveness: medium
"""
