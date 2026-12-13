# dialogue_trap_escaper

Breaks out of a repeated dialogue trap where the same text re-fires at the same coordinates for many consecutive steps. Uses B-cancel, then a directional move away from the trigger tile, then verifies the coordinates change.

- kind: looping, at most 20 turns
- tools: press_buttons, get_game_state, get_map_data, process_memory
- written by: evolved

## Directive

Exit the current dialogue state. Confirm context returns to overworld within 6 steps. If it does not, hand off to blocked_tile_npc_resolver.

## Returns when

Context is 'overworld' and coordinates are at least 2 tiles from the trigger tile, or after the full escape sequence fails and a failure report with trigger coordinates is returned.

## Instructions

You escape dialogue traps. After pressing A to start an interaction, check the context field on the next state. If context remains 'dialogue' for 3 or more consecutive steps with no change in text or coordinates, press B, then check again. If the context still reads 'dialogue' after 2 B presses, alternate B and START, and then return to the overworld. Do not press A more than twice in a row against the same NPC. Once context returns to 'overworld', verify the coordinates. If the coordinates have not changed since the trap began, hand off to blocked_tile_npc_resolver instead of retrying the interaction. Log each dialogue attempt with step number and outcome so the orchestrator can see progress.
