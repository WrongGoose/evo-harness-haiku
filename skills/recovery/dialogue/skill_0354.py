"""bounded_dialogue_advance_until_overworld

When stuck in dialogue context with unparsed or silent tool loops, press A up to a bounded number of times, checking game state before each press. Stops as soon as the context is no longer dialogue. Returns the step count and final position for verification. Use this instead of repeated tool calls that produce no output.

effectiveness: high
"""
