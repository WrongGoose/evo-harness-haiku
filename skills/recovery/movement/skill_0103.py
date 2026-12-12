"""verified_press_until_position_changes

Forces a real button press and verifies position after each attempt. Cycles through the given directions (default LEFT, UP, RIGHT, DOWN) and stops as soon as the player's coordinates change. Use when tool_calls produce no action or the agent is stalled on the same tile.

effectiveness: high
"""
