"""bounded_directional_walk_stall_exit

Presses one direction up to max_steps times, verifying the player's coordinates after each press. Exits early after two consecutive non-moving presses to avoid stalls. Returns the final position, moved step count, and trail. Use it to commit to a short straight-line move when deliberation is looping, for example stepping right along a row around an NPC.

effectiveness: high
"""
