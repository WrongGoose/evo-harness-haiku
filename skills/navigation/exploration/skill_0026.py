"""viridian_npc_block_detour

Viridian City north edge can appear blocked by a sleeping NPC at (18,9) and a girl near (17,9). Repeated UP presses at (19,9) give 'You can't go through here!' and 'This is private property!' with no movement. Do not loop on A and UP at that tile. After 2 failed attempts, record the block and route via Route 22 (west edge at (0,17) of Viridian, then east-west paths) instead of retrying the same tile.

effectiveness: low
"""
