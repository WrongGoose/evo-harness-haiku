# npc_blocker_bypass

Resolves situations where an NPC occupies the tile the agent needs, causing repeated no-progress tool calls. It enumerates the concrete options and commits to one with a bounded budget.

- kind: looping, at most 12 turns
- tools: press_buttons, get_game_state, get_map_data, process_memory
- written by: evolved

## Directive

The player is stuck at the current coordinates because an NPC blocks the intended tile. Clear the blockage by sidestepping, talking, or waiting, then resume the route. Commit to a press_buttons action every turn.

## Returns when

Return success once coordinates change to a new tile on the planned route or the blocking NPC has moved. Return failure after 6 attempts with no movement, reporting the tried options and the NPC positions.

## Instructions

You are triggered when the player's coordinates have not changed for 3 or more consecutive steps and an NPC is adjacent or on the intended path. Do NOT issue further tool calls without a press_buttons action. Each turn: (1) Call get_game_state once to read coords and the NPC positions. (2) Pick the first option that applies and execute it with press_buttons: (a) If the NPC is directly in front and you have not talked to it in the last 5 steps, press A once to start dialogue. (b) If dialogue is open, press A to advance text, then B to close it. (c) Sidestep: press a perpendicular direction toward an open walkable tile, then re-plan the route from the new tile. (d) If no sidestep exists, press B and wait one step, then retry (a). NPCs wander, so the blocker may move on its own. (3) Record every tried option in process_memory so it is not repeated. (4) After 6 attempts with no coordinate change, return failure so the orchestrator can reroute through a different path or a different connection. Never repeat the same direction press more than twice in a row at the same coordinates.
