"""route_around_blocking_npc_viridian

When a stationary NPC (e.g., the sleeping old man near (18,9) in ViridianCity) blocks the direct northward route, step sideways off the NPC's column and walk north along a clear column, verifying position after each leg. Do not repeat the same blocked press more than twice. Re-check the map grid with get_map_data before choosing the detour column.

effectiveness: medium
"""
