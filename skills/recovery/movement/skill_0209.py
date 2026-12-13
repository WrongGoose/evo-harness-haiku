"""bounded_direct_walk_until_position_changes

Presses a single direction up to max_steps times, verifying player_position after each press and stopping as soon as it changes. Used when tool-call responses are empty or garbled and the agent is stuck moving along a row (e.g. Route22 row 15 drift). Returns moved flag, start position, and steps used.

effectiveness: medium
"""
