"""forced_unstick_direction_sweep_verified

When the agent produces no usable action (idle tool_calls, garbled reasoning) and position is unchanged, press directions in a fixed cycle via code, checking coordinates after each press and stopping on the first position change. Returns moved flag, tries used, and before/after positions.

effectiveness: high
"""
