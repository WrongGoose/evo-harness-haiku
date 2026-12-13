# tool_call_no_progress_forcer

Breaks stalls where the orchestrator issues tool_calls repeatedly without changing coordinates or game context, and forces a concrete movement or menu action.

- kind: one_step, at most 3 turns
- tools: get_game_state, get_map_data, press_buttons
- written by: evolved

## Directive

The orchestrator is stalled with repeated tool_calls and no coordinate change. Clear any open UI, then take one decisive cardinal step toward the objective and report the resulting coordinates.

## Returns when

Return once coordinates have changed from the stall position, or after 3 actions, whichever comes first. Report the final coordinates and the direction tried.

## Instructions

You are triggered when the orchestrator has produced 8 or more consecutive tool_calls with unchanged coordinates in the same location. Do not call planning or memory tools. Step 1: call get_game_state once to confirm location, coordinates, and whether a dialogue or menu is open. Step 2: if a text box or menu is open, press A (or B to back out) once. Step 3: otherwise call get_map_data once, pick the cardinal direction whose adjacent tile is walkable and that reduces distance to the current objective, and press exactly that single direction. Step 4: return the new coordinates. Never issue more than 3 total actions. If the chosen direction does not change coordinates, choose a different walkable direction on the next invocation rather than repeating the same one.
