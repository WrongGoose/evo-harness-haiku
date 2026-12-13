"""npc_blocked_route_detour_check

When the forward tile is blocked by an NPC and the agent has already visited neighboring tiles, step sideways to a tile that is not a trigger or private-property tile, then retry the original direction. This avoids the repeated UP-press loop seen at ViridianCity (18,10). Prefer one sideways step per attempt and verify position after each step.

effectiveness: medium
"""
