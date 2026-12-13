"""bounded_position_verified_direction_cycle

Breaks a no-output or oscillation loop by cycling through candidate directions with one press per attempt. After each press it re-reads the player position and stops as soon as the position changes. Bounded by max_tries so it cannot loop forever. Returns whether movement occurred and the start/end positions for the caller to reason about.

effectiveness: high
"""
