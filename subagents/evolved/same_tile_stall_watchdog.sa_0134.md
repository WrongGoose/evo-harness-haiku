# same_tile_stall_watchdog

Looping watchdog that activates when the agent's coordinates and map have not changed for N consecutive steps (N about 6). It diagnoses the cause (blocked by NPC or wall, stuck in a menu or dialogue, input not registering) and forces a concrete, distinct escape sequence before returning control.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, process_trajectory_history, replan_objectives, run_code
- written by: evolved

## Directive

The player has been stuck at the same tile for multiple steps. Diagnose the cause, try directions and inputs not yet used recently, verify movement with get_game_state, and return once the player has moved or the blockage is reported.

## Returns when

Coordinates changed by at least 2 tiles, or context changed out of a stuck state, or all distinct directions failed and a replan has been requested.

## Instructions

You are triggered when the player has remained on the same map tile for several consecutive steps. Do not repeat the previous input pattern. Step 1: call get_game_state and record context (overworld, menu, dialogue, battle) and coordinates. If the context is not overworld, press B several times, then A once, to clear menus or text, and check that the context changes. Step 2: if in overworld, call get_map_data to find the nearest walkable tile in a direction not yet tried in the last 20 steps. Step 3: execute a different direction set, for example one of the four cardinal directions as a 2-to-3-step sequence, then verify coordinates changed. Step 4: if coordinates still have not changed after 3 distinct directions, treat the tile as blocked. Pick a target 3 or more tiles away and route around it using replan_objectives. Never issue the same 4-input sequence twice in a row. Keep a short log of which directions failed. Return when coordinates have changed by at least 2 tiles or the context has switched to a non-stuck state. If you cannot move after all attempts, report that the area is blocked and recommend a replan to the orchestrator.
