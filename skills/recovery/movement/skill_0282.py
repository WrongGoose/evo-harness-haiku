"""bounded_position_verified_loop_breaker

Breaks a no-progress loop by cycling through candidate directions with a hard press cap. Stops as soon as the player's position changes, and returns whether it moved so the caller can escalate or re-plan.

effectiveness: medium
"""
