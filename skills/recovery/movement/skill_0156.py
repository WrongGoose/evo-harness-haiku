"""low_hp_bounded_escape_sweep_verified

Deterministic fallback when the agent is stalled at low HP with no usable reasoning. Tries each direction in turn, checks the position after each press, and stops once the position changes. Capped at a fixed number of presses so it cannot loop forever.

effectiveness: medium
"""
