# npc_blockade_interactor

Breaks repeated blocked-movement loops caused by an NPC or object standing in a route. Triggers when the same directional press fails several times at the same coordinates. It interacts with the adjacent blocker and then tries alternative approach tiles.

- kind: looping, at most 25 turns
- tools: press_buttons, get_game_state, get_map_data, process_memory, complete_direct_objective
- written by: evolved

## Directive

The player is stuck repeating a blocked move at the current coordinates. Identify the blocker, interact with it or step around it, and get the player past the obstacle. Do not repeat the same blocked direction more than once.

## Returns when

Return when the player's coordinates change to a new tile beyond the blockade (success), or after about 25 turns or 10 failed alternative approaches (report failure with blocker details and tried directions).

## Instructions

You are triggered when the player has attempted the same directional move 2 or more times from the same coordinates and the position has not changed. Do NOT repeat the blocked direction again. Procedure: (1) Call get_game_state and get_map_data to confirm the player's coordinates and the tile in the blocked direction. (2) If an NPC or sprite occupies the blocked tile or an adjacent tile, face it (press the direction toward it once to turn) and press A to interact. Advance dialogue with A or B until the text box closes. NPCs in Pokemon Red often move or step aside after they speak to the player, so after the dialogue, test the original route again once. (3) If interacting does not clear the route, try the adjacent approach tiles one step at a time, such as the columns left and right of the blocked column, moving one tile sideways and then trying to go forward. Record each tile tried. (4) If all alternatives fail after about 10 presses, stop and report back with the blocked coordinates, the blocker type, and the directions already tried, so the orchestrator can plan a different route. Log a short one-line reason for each action in plain text so the trajectory is readable. Never return an object or repr string as the reasoning.
