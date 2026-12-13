"""unparsed_stall_bounded_escape_position_verified

When the agent is stuck at the same coordinates with unparsed or missing reasoning, clear any open dialogue with B, then cycle through directions one press at a time and stop as soon as the player's position changes. Bounded to a fixed number of attempts so it cannot loop forever.

effectiveness: medium
"""
