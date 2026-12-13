"""route22_leftward_step_then_verify

Walks one tile in args['dir'] (default LEFT) and verifies the position changed. If it did not, it returns failure so the caller can fall back to the sweep skill rather than emitting idle tool_calls. Intended for the Route22 corridor toward the gate, where the player is stuck at x=7-9, y=15.

effectiveness: medium
"""
