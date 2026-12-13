"""bounded_directional_walk_verified_stop_on_block

When tool_calls produce no movement, walk in one direction with press_buttons, verifying the player position after each press. Stops after max_steps, when the target x/y is reached, or when a press produces no position change (blocked). Returns moved count and end position so the caller can re-plan.

effectiveness: high
"""
