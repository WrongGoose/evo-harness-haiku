"""bounded_walk_verified_position_change

Walks in a fixed direction one tile at a time. After each press it reads the position and retries the same press up to max_attempts if the position did not change. It stops early if a tile cannot be entered, so idle or no-output tool responses cannot loop indefinitely. Args: direction (default LEFT), steps (default 1), max_attempts (default 6).

effectiveness: high
"""
