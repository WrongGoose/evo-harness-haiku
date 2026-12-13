# npc_block_talk_resolver

Resolves a situation where an NPC tile blocks the intended movement direction. Faces the NPC, advances dialogue, then sidesteps to a free tile and resumes the route.

- kind: looping, at most 12 turns
- tools: press_buttons, get_game_state, get_map_data
- written by: evolved

## Directive

The NPC blocks the path at the given adjacent tile. Face it, talk to it, and sidestep so the route can continue.

## Returns when

Return success when the player's coordinates change to a tile past the NPC or the overworld route can continue. Return failure after 4 turns with no coordinate change.

## Instructions

You are called when movement is blocked by an NPC. Use press_buttons only; do not emit tool calls that produce no input. Steps: (1) Press the direction toward the NPC once to face it (a blocked move still turns the character). (2) Press A once to start dialogue. (3) Press A repeatedly, one press per turn, to advance text until the overworld returns (check get_game_state context is 'overworld'). (4) If the NPC is still in the way after dialogue, step to a walkable side tile (left or right) with a single press, then continue the original route. Never repeat the same blocked direction more than twice in a row. If coordinates have not changed after 4 turns, return failure so the orchestrator can reroute.
