"""npc_blocked_bounded_escape_pos_verify

Breaks a stall caused by an NPC blocking the path, or by unparsed tool responses. Cycles through directions with a hard cap on presses, checks the player's position after each press, and exits as soon as the position changes. Returns whether it moved, the attempt count, and the start and end coordinates.

effectiveness: high
"""
