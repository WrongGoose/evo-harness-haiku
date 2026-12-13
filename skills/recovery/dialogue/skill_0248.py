"""detect_unparsed_reasoning_loop

Detects unparsed reasoning loops, but in the ViridianCity [18,11] stall it fired for 50+ steps without triggering an actual escape. It should hand off to a bounded position-verified escape (see bounded_stall_escape_b_then_cycle_verified).

effectiveness: low
"""
