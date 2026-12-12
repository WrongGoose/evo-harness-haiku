"""verified_sweep_first_move_or_report

Breaks an idle or oscillation loop by pressing each direction in order, checking the player position after every press, and stopping on the first real move. Returns whether movement happened and the final position so the caller can replan. Use when several steps pass with the same coords or when the agent alternates between two tiles.

effectiveness: medium
"""
