# stationary_loop_watchdog

Detects when the player's coordinates and map have not changed for several consecutive steps despite movement inputs, and forces a change in input class (menu, dialogue, direction sweep, or interaction) to break the stall.

- kind: looping, at most 25 turns
- tools: press_buttons, get_game_state, get_map_data, process_trajectory_history, process_memory
- written by: evolved

## Directive

Detect stationary loops including tool_calls no-ops at 5+ steps unchanged and force a press_buttons input with verification.

## Returns when

Return when the player's coordinates change from the stall cell, or after one full input sweep (dialogue clear, A/B, four directions, START/B) fails to move the player, in which case report that the cell appears fully blocked and recommend a different route or target.

## Instructions

Monitor for stationary loops that include tool_calls steps with no action output. If Coords have been unchanged for 5 or more steps, do not wait for a planner. Issue a press_buttons input immediately (B first, then a sideways step). Count every tool_calls step without a press_buttons as a stall step. At 8 stall steps, hand off to tool_call_no_op_breaker.
