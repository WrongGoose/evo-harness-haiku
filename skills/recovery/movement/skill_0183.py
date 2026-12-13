"""bounded_verified_unstick_sweep_inline

Bounded direction sweep for when the agent produces no usable output or stays on the same tile. Tries each direction up to max_tries, verifies position change via get_game_state after each press, and returns early on movement. Does not depend on model reasoning.

effectiveness: high
"""
