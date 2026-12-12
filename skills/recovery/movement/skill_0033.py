"""garbled_reasoning_fallback_action

Guidance skill for when the agent's reasoning output is unparseable (raw object reprs or empty text) or when the same coordinates repeat for 3+ steps. Do not keep re-deriving the map. Immediately run stall_escape_verified_direction_sweep, then issue one concrete move toward the current goal and verify the coordinate change before planning further.

effectiveness: high
"""
