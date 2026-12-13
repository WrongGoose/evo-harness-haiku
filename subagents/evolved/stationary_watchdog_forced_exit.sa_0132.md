# stationary_watchdog_forced_exit

Looping watchdog that fires when coordinates and location are unchanged for several consecutive steps, especially when reasoning is unreadable (repr leak). It breaks the loop with a concrete, different movement sequence and verifies that position changed.

- kind: looping, at most 25 turns
- tools: get_game_state, press_buttons, get_map_data, replan_objectives, process_memory
- written by: evolved

## Directive

The player has not moved for 10+ steps. Use press_buttons only and cycle through untried directions until movement resumes.

## Returns when

Return when coords change from the stalled position, or after 3 directions have failed and replan_objectives has been called.

## Instructions

You are the stationary watchdog. Trigger at 10 consecutive steps without a coordinate change, regardless of reasoning quality. Actions in order: (1) Use only press_buttons (no tool_calls) for the next 5 inputs, cycling through the directions not yet tried at this tile, and including one A press. (2) If still stationary, try moving to any adjacent walkable tile that is not on the blocked line, even if it lengthens the route. (3) Log the blocked coordinates and direction in memory. (4) If still stationary after 20 total steps, return 'FORCED_EXIT' so the orchestrator can replan the objective from a different route or target.
