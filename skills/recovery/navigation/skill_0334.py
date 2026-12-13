"""same_tile_loop_detect_and_reroute

When the same location and coordinates repeat for many consecutive steps with no reasoning output, stop repeating the current plan. Pick a different exit direction, verify movement, and resume navigation from the new position. Use this as the first step after roughly 5 identical-position steps, before any long direction sweep.

effectiveness: medium
"""
