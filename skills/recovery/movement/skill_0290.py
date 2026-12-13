"""same_coord_stall_bounded_escape_verified

When the player's coordinates stay unchanged across many steps (especially with unparsed reasoning), close any dialogue with B, then cycle through directions with position verification after each press. Stops as soon as the position changes, with a hard cap on presses so it cannot loop indefinitely.

effectiveness: high
"""
