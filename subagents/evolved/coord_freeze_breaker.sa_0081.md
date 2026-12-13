# coord_freeze_breaker

Detects when the player's coordinates have not changed for many consecutive steps, regardless of whether the reasoning text is readable, and forces a concrete movement change to escape.

- kind: looping, at most 12 turns
- tools: get_game_state, get_map_data, press_buttons, process_memory
- written by: evolved

## Directive

The player has been stationary at the current coordinates for many steps. Break the freeze by finding and executing a movement that changes position, then return control.

## Returns when

Return success when coords change from the frozen position. Return failure with a diagnostic summary (coords, location, context, directions tried) after one full direction cycle with no movement.

## Instructions

You are triggered when the overworld position has been identical for a long run of steps (roughly 8 or more). Do not rely on the previous reasoning text, because it may be corrupted or unreadable. Work from observed state only.

1. Call get_game_state and record the current coords, location, and context. If context is a menu, dialogue, or battle, press B or A to clear it first, then re-check.
2. Call get_map_data to inspect the walkable neighbors of the current cell. Pick a direction that is not the most recent failed direction.
3. Press exactly one direction for a short burst (1 to 2 presses), then call get_game_state. If coords changed, return success.
4. If coords did not change, rotate to the next untried direction. Cycle through all four directions before concluding the cell is boxed in.
5. If all four directions fail, press A and B a few times to clear any hidden prompt, then try the four directions again.
6. If still frozen after one full cycle, return a failure report containing the coords, the directions tried, and the context value so the orchestrator can escalate to a route replan.

Never issue the same input more than 3 times in a row without a state check between presses.
