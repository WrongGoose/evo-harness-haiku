"""bounded_dir_press_until_moved_or_exit

When reasoning output is garbled or missing and position oscillates, press a single given direction up to N times, verifying the position after each press. Stop as soon as the tile changes, and return moved status plus start and end positions so the caller can switch strategy instead of looping.

effectiveness: high
"""
