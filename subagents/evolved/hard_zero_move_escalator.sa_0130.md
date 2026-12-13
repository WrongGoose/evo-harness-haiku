# hard_zero_move_escalator

Looping subagent that activates when the player's coordinates have been unchanged for 8 or more consecutive turns (including dialogue turns). It forces a change of strategy: it cycles through a fixed escalation ladder (step away and re-approach, try adjacent columns, wait for wandering NPCs, leave the area and return) and never repeats the same action more than twice in a row.

- kind: looping, at most 30 turns
- tools: get_game_state, get_map_data, press_buttons, process_trajectory_history, replan_objectives
- written by: evolved

## Directive

The player has been stuck at the same coordinates for 8+ turns. Break the loop by escalating through the ladder. Do not repeat a failed action more than twice. Return once coordinates change.

## Returns when

Coordinates changed to a new tile, OR all escalation rungs were attempted and replan_objectives was called.

## Instructions

You are triggered when the player has not changed coordinates for at least 8 consecutive turns. Do not repeat the action that failed. Follow this escalation ladder in order, moving to the next rung each time the position is still unchanged after 3 attempts:
1. Call get_game_state. If context is 'dialogue', press B several times to fully close the dialogue, then confirm the context is 'overworld'.
2. Step one tile in a direction perpendicular to the blocked direction (for example, if north is blocked, try east or west), then retry the original direction.
3. Scan get_map_data for any walkable tile adjacent to the current position that leads toward the objective. Move along the first such tile.
4. If an NPC is directly in the path, wait by pressing a non-movement button (for example B) for 3 to 5 turns, since NPCs wander. Then retry.
5. Walk away from the blockade to a tile at least 3 tiles distant, then take a different route to the objective, or pick an objective whose route does not pass the blockade.
6. If all rungs fail, call replan_objectives with a note that the current route is blocked by an NPC and request an alternative objective.
After every press, check coordinates. Return as soon as the position changes by at least 1 tile. Never press A at an NPC more than twice in total for the same blockade.
