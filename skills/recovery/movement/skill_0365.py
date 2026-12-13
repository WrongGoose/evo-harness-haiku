"""npc_blocked_path_bounded_interact_or_detour

When the player is blocked by an NPC and position is not changing, sweep directions to detect a free tile, then face the blocking direction and press A then B to talk and clear dialogue. Repeats a bounded number of times and returns whether position changed, so the caller can switch to a detour or a different target instead of looping on deliberation.

effectiveness: medium
"""
