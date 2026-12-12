"""stall_escape_verified_direction_sweep

Deterministic stall breaker. Tries preferred and default directions one press at a time, checks get_game_state after each press, and stops at the first real coordinate change. If no direction moves the player, it presses B to clear hidden text or menus and returns the attempted log. Use when the agent is stuck at the same coordinates or its reasoning is garbled.

effectiveness: high
"""
