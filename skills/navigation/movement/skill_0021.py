"""face_ball_then_interact

Gets an object adjacent to the player by first moving to a tile directly below or beside it so that the facing direction points at it, then pressing A. Works around diagonal-only adjacency, which made the Charmander ball unreachable from (5,3) in Oak's lab. Caller passes a direction for the approach step.

effectiveness: high
"""
