"""idle_noop_verified_unstick

Breaks a no-op tool-call loop. Optionally presses B to close any hidden menu or dialogue, then sweeps directions one press at a time, checking player_position after each press and stopping on the first change. Bounded by max_presses so it cannot loop forever.

effectiveness: high
"""
