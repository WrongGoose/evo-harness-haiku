"""npc_blocker_talk_then_advance

When the player is stuck against a stationary NPC (e.g., Viridian City old man at the tile directly north), face the NPC, press A to trigger its dialogue/tutorial, advance and close the dialogue with bounded presses, then attempt to move past. Verifies progress by comparing player_position against the starting position. Bounded so it cannot loop indefinitely.

effectiveness: medium
"""
