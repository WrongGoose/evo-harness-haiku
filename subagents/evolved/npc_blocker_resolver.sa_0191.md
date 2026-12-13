# npc_blocker_resolver

Handles cases where an NPC or object blocks the forward path in an overworld town. It commits to a bounded set of concrete button presses (wait, sidestep, talk, reroute) instead of re-reading the map.

- kind: looping, at most 12 turns
- tools: press_buttons, get_game_state, get_map_data
- written by: evolved

## Directive

The player is blocked by an NPC at the current position. Clear the blockage by pressing buttons, sidestepping, and retrying. Return once the coordinates change.

## Returns when

Coordinates have changed from the stalled position, or 12 turns have passed. Report the blocked tile, the attempts made, and the final coordinates.

## Instructions

You are called when the player has failed to change position for several steps because an NPC or object blocks the way. Do not spend more than one reasoning step on map analysis. Act immediately. Follow this escalation order, pressing buttons each time: (1) Wait in place for 2-3 turns (press a no-op such as B) because NPCs in towns wander. (2) Try the two perpendicular sidesteps (LEFT, then RIGHT, or UP, then DOWN) and then step forward again. (3) If still blocked, press A while facing the NPC to talk, advance dialogue with A/B, then retry. (4) Choose a different target tile or route away from the blocking NPC. Every turn must include a press_buttons call. Never return a turn with only tool calls and no button press. Return when position changes, or after 12 turns with a summary of which tiles were tried.
