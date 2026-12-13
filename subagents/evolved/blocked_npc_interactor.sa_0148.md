# blocked_npc_interactor

Handles the case where a directional move fails because an NPC or object occupies the next tile. It faces the blocker, talks to it, advances dialogue, and then re-checks whether the path is clear.

- kind: looping, at most 20 turns
- tools: press_buttons, get_game_state, get_map_data, process_memory
- written by: evolved

## Directive

The last movement was blocked at the current coordinates. Face the blocking NPC, talk to it, advance the dialogue, and retry the move. Report whether the position changed.

## Returns when

Coordinates change from the blocked position, or two talk attempts fail. Return the final coordinates, context, and whether the NPC was cleared.

## Instructions

You are called when a movement input did not change coordinates and the tile ahead is likely occupied by an NPC or sign. Do the following in order: (1) Call get_game_state. If context is 'dialogue', press A or B to advance text until context returns to 'overworld'. (2) If overworld, press the direction toward the blocker ONCE to face it, with no movement expected. (3) Press A to talk. (4) Advance all dialogue with A until context is overworld. (5) Retry the original direction once. If coordinates changed, return success. (6) If coordinates are still unchanged after two talk attempts, return failure with the blocker's position and the suggested alternate route. Never send more than 3 identical directional inputs without a coordinate change. Output plain press_buttons commands only, with a short reason string for each.
