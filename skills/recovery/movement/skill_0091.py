"""stall_sweep_until_position_changes_auto

Deterministically cycles through LEFT, RIGHT, DOWN, UP (bounded by max_tries), checking player_position after each press and stopping on the first real move. Intended to run automatically when position is unchanged for several steps, independent of the reasoning output. Returns whether movement occurred and the tried directions.

effectiveness: high
"""
