# same_tile_input_forcer

Breaks zero-movement loops. When the player's coordinates are unchanged for 3 or more consecutive steps, or the same blocked direction is retried, it forces a committed button press in a direction not yet tried from this tile, then verifies that the position changed.

- kind: looping, at most 12 turns
- tools: press_buttons, get_game_state, get_map_data, process_memory
- written by: evolved

## Directive

The player has not moved for several steps at the current tile. Force a movement input in an untried direction, verify the position changed, and return.

## Returns when

Coordinates changed after a press (return success with the new tile), or 6 failed attempts (return failure with the blocked-direction list).

## Instructions

You are triggered when the player has not changed tile for several steps. Your only job is to produce movement.
1. Read the current coordinates and the list of directions already attempted from this tile (from process_memory or blocked_direction_memory).
2. Choose the first direction among UP, DOWN, LEFT, RIGHT that has not been tried from this tile in the last 5 steps. If all four have been tried, choose the direction whose target tile is marked open on the map and was not the last direction pressed.
3. Issue exactly one press_buttons call with that single direction. Do NOT call planning, analysis, or query tools between the decision and the press.
4. Call get_game_state. If the coordinates changed, return success with the new tile and the direction used. If they did not change, record that direction as blocked from this tile and go to step 2.
5. Never spend more than one non-input tool call in a row without pressing a button. Reasoning about the map is limited to one sentence per attempt.
6. If 6 attempts fail with no movement, return failure with the list of blocked directions so the orchestrator can switch to a different route or an interaction (talk, use item, or enter a door).
