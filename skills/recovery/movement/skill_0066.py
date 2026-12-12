"""route22_stall_detect_then_sweep

Detects a stall on Route22 by comparing the current position to a remembered position over several calls. If the position is unchanged, it runs a bounded direction sweep and then reports the new position. It does not try to plan a path from free-form reasoning. Intended to fire before the agent repeats the same tool call more than about 3 times.

effectiveness: medium
"""
