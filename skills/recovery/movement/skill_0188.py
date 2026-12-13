"""bounded_blocked_tile_escape_verified

Escape a blocked tile when the agent is stuck producing no progress. Tries each direction at most once per cycle (DOWN, LEFT, RIGHT, UP, skipping the last blocked direction first), verifies position after every press, and stops as soon as the position changes. Hard-bounded to 8 presses so it cannot spin forever.

effectiveness: high
"""
