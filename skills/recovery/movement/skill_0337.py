"""same_position_bounded_direction_escape_verified

When the agent is stuck at the same coordinates across many steps with unparsed or missing reasoning, try each direction in order for a bounded number of presses, checking the position after each direction. Stops as soon as the position changes. Avoids endless re-pressing of a blocked direction.

effectiveness: medium
"""
