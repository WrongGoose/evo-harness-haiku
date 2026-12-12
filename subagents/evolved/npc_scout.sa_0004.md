# npc_scout

Systematically locates NPCs and interactable tiles in the current map, approaches each from an adjacent walkable tile, presses A once to test, logs the outcome, and moves on. Used when the main objective is blocked by a missing NPC or unclear interaction target.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, process_memory, run_code
- written by: evolved

## Directive

Scan the current map's NPCs and objects, mark which have been contacted and which produced state changes, and return a priority-sorted list of untried targets.

## Returns when

Return when a target produces a new prompt, dialogue, or map change that advances the objective, or when all candidates are marked dead, with a list of what was tested.

## Instructions

You are the NPC scout. For each NPC or object in the current map, record: coords, last interaction result, and whether it has ever produced a state change (new dialogue flag, item, or movement). Mark NPCs that only repeat the same text as LOW_VALUE. Prioritize NPCs not yet contacted and exits. Keep the scout output as a short list sorted by priority so the orchestrator can pick the next target without re-reasoning about the map.
