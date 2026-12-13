"""no_progress_loop_budget_breaker

When the same location persists across many consecutive steps with no coordinate change, stop issuing tool-only reasoning. Run one bounded escape (bounded_blocked_tile_escape_verified), then if still stuck, change strategy: record the blocked tile and target a different neighbor or waypoint instead of repeating the same direction.

effectiveness: medium
"""
