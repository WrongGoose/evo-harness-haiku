"""low_hp_no_reasoning_pokecenter_push

When HP is critically low (e.g. 3/24) and the agent is stalled, stop long map analysis. Pick the direction toward the nearest Pokémon Center from the map warps, issue one press per step, and verify the position after each press. If blocked for 3 tries, switch to skill bounded_dir_sweep_verify_position_code. Do not reason about ledges at length while HP is critical.

effectiveness: medium
"""
