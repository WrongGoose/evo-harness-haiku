# ledge_retry_guard

Prevents repeated attempts at a direction that a previous step reported as blocked or a one-way ledge. Forces one alternative route or a reset of the position.

- kind: one_step, at most 8 turns
- tools: get_map_data, press_buttons, process_memory
- written by: evolved

## Directive

The last press from this tile in the same direction failed. Choose a different direction and record the block.

## Returns when

Return after one press_buttons call with the new direction and the updated blocked-direction note.

## Instructions

Given a blocked or ledge tile, do not press that direction from the same tile again. Check get_map_data once. Pick the nearest open tile in a different direction, or step sideways one tile before retrying the goal direction. Write the blocked tile and direction to process_memory. Make at most one press_buttons call per invocation and return the chosen direction.
