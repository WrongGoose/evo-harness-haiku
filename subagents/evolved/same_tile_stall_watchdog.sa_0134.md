# same_tile_stall_watchdog

Looping watchdog that activates when the agent's coordinates and map have not changed for N consecutive steps (N about 6). It diagnoses the cause (blocked by NPC or wall, stuck in a menu or dialogue, input not registering) and forces a concrete, distinct escape sequence before returning control.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, process_trajectory_history, replan_objectives, run_code
- written by: evolved

## Directive

Coords have been stuck at [17,10] in ViridianCity for over 40 steps. Confirm state, test each cardinal direction once with verification, and if all are blocked, request a replan instead of retrying the same route.

## Returns when

Coordinates changed by at least 2 tiles, or context changed out of a stuck state, or all distinct directions failed and a replan has been requested.

## Instructions

Trigger: coords unchanged for 5 or more consecutive steps, regardless of reasoning content. On trigger, do the following in order: (1) call get_game_state and get_map_data to confirm location and collision layout around the current tile; (2) if context is not overworld, press_buttons ['b'] then ['a'] once and re-check; (3) if overworld, try the four cardinal directions one at a time with a state check after each, recording which ones succeed; (4) if all four fail, call replan_objectives to request a different route target, since the current route is likely blocked by a NPC or ledge. Do not repeat a failed direction more than once per trigger. Return to the orchestrator with the list of tested directions and their outcomes.
