"""detect_unparsed_reasoning_loop

Detects unparsed reasoning loops, but in the latest trajectory it did not stop repeated tool_calls with no movement. Pair it with a bounded, position-verified press skill (e.g., bounded_building_exit_then_north_verified).

effectiveness: low
"""
