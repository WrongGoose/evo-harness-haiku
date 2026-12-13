"""npc_block_bounded_sweep_pos_verify

Escapes an NPC-blocked or unparsed-output stall without relying on reasoning text. Cycles through directions (default DOWN, RIGHT, LEFT, UP), presses one at a time, checks player_position after each press, and stops once the position changes or the try budget is spent. Returns whether it moved, the start and end positions, and the number of tries.

effectiveness: high
"""
