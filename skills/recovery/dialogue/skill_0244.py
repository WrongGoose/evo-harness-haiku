"""bounded_dialogue_flush_press_a

When stuck in a dialogue context with no progress (e.g., nurse healing text in a Pokemon Center), press A a bounded number of times, checking state between presses, and stop as soon as the context leaves dialogue. Returns the final state so the caller can decide the next action. Prevents long no-output tool-call loops.

effectiveness: high
"""
