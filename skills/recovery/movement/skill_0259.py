"""stall_detect_same_tile_exit_building_or_sweep

Stall policy. If the position is unchanged across several turns with no parsed reasoning, first try the warp-exit step (DOWN) when inside a building, then fall back to a bounded unstick sweep. Never issue unbounded tool calls.

effectiveness: medium
"""
