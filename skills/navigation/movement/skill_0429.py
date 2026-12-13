"""detour_around_blocking_npc_check_map_first

When an NPC blocks the straight route (e.g., a sleeping old man in Viridian City), read get_map_data before moving and pick a walkable side column. Verify each step's position change instead of repeating the blocked direction. Prevents re-pressing the same blocked direction for dozens of steps.

effectiveness: medium
"""
