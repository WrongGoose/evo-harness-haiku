"""unchanged_position_hard_break_verified_move

Hard loop breaker for when the player's coordinates do not change across several tool calls. Presses the given directions one at a time, verifying position after each press, and stops on the first real move. Use when the agent is stalled (e.g. Route22 [10,14] for 50 steps) and has no working plan.

effectiveness: high
"""
