"""bounded_verified_walk_sequence

Execute a short list of single-direction presses (args['dirs']) one at a time, reading the position after each press. Stops after max_steps or on the first blocked step, so it cannot loop silently when the model emits empty tool_calls. Returns the final position and a per-step log.

effectiveness: high
"""
