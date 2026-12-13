# npc_blockade_wait_then_detour

Handles a single NPC standing in a narrow passage. NPCs wander, so the first response is to wait briefly, then route around via an adjacent open column or row rather than oscillating.

- kind: looping, at most 15 turns
- tools: press_buttons, get_game_state, get_map_data
- written by: evolved

## Directive

An NPC is blocking the path. Wait briefly, then detour sideways and continue toward the target.

## Returns when

Return when the player is past the NPC and at least 2 tiles closer to the target, or when no open sideways route exists (report the blocked tiles).

## Instructions

Use this when the player is adjacent to an NPC that blocks the intended direction. Step 1: call get_map_data to identify open tiles in the rows and columns adjacent to the player. Step 2: wait by pressing a non-moving button (B) for 2 turns and recheck the NPC position, since NPCs often move. Step 3: if the path is still blocked, pick the nearest open tile that is one step sideways and has an open tile beyond it in the target direction, then commit to that sideways step. Step 4: after the sideways step, continue toward the target using navigate_to. Do not return to the tile you just left unless every alternative is confirmed blocked. Avoid trigger tiles (signs, doors, ledges) unless they are the only route; if a trigger dialogue appears, press A to advance it and then continue. Keep reasoning to one line per turn.
