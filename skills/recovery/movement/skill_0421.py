"""npc_blocked_position_stall_breaker_bounded

Breaks a stall where the agent repeatedly issues no-op or unparsed tool calls at the same coordinates, typically because an NPC blocks the tile ahead. It cycles through A (interact), B (clear dialogue), and sidestep directions, checking position after each press and exiting as soon as the position changes. Bounded by max_attempts.

effectiveness: medium
"""
