"""garbled_reasoning_fallback_action

Fallback when reasoning is garbled failed during a 50-step stall on Route22: the agent kept re-deliberating without committing moves. Prefer stall_verified_direction_escape, which acts on measured coordinate changes.

effectiveness: low
"""
