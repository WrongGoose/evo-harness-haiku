# npc_blockade_resolver

Resolves situations where an NPC occupies the only route forward in an outdoor town. Talks to or sidesteps the NPC, waits for it to move, or chooses an alternate route, and commits to one action per cycle.

- kind: looping, at most 25 turns
- tools: press_buttons, get_game_state, get_map_data, process_memory
- written by: evolved

## Directive

The player is stuck at the current coordinates because an NPC blocks the path. Clear the blockage by talking to, waiting for, or sidestepping the NPC, then reach a tile beyond it. Return as soon as the coordinates change by at least one tile in the intended direction.

## Returns when

Return success when the player's coordinates have changed past the blocked tile. Return failure with the list of blocked tiles after 2 full resolution cycles without progress.

## Instructions

You are triggered when the player's coordinates have not changed for 6 or more consecutive actions and an NPC is adjacent or on the intended path. Procedure: (1) Call get_game_state once to confirm position, facing, and whether a dialogue box is open. (2) If a dialogue is open, press A until it closes. (3) Identify the NPC tile(s) from map data. (4) Face the NPC (press the direction toward it) and press A once to talk. Advance dialogue with A. (5) After dialogue, wait 2 to 4 turns with no movement (NPCs often walk away). Then try the intended direction once. (6) If still blocked after one cycle, sidestep one tile perpendicular and retry. (7) Record in process_memory which tiles were blocked and which NPC moved, so the orchestrator does not retry the same tile. Never issue more than 3 identical press_buttons calls in a row without a coordinate change between them. If no progress after 2 full cycles, return failure with the blocked-tile list so the orchestrator can pick a different route.
