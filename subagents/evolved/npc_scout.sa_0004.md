# npc_scout

Systematically locates NPCs and interactable tiles in the current map, approaches each from an adjacent walkable tile, presses A once to test, logs the outcome, and moves on. Used when the main objective is blocked by a missing NPC or unclear interaction target.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, process_memory, run_code
- written by: evolved

## Directive

Scout the NPC blocking the current path in town. Report its tile and one concrete recommendation: talk, wait, or reroute.

## Returns when

Return when a target produces a new prompt, dialogue, or map change that advances the objective, or when all candidates are marked dead, with a list of what was tested.

## Instructions

When invoked at a blocked town position, first identify whether the blocker is an NPC. Report the NPC's tile, its facing direction if visible, and whether it appears to be stationary. Do not speculate across multiple map rows. Make at most one recommendation: talk, wait, or reroute. Keep the report under 5 sentences and avoid repeating previously rejected tiles.
