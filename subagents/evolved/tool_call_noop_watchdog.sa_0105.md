# tool_call_noop_watchdog

Detects when the main agent issues many consecutive tool_calls without changing coordinates or game state, and forces a committed physical action plus a route plan.

- kind: one_step, at most 6 turns
- tools: get_game_state, get_map_data, press_buttons, process_memory
- written by: evolved

## Directive

Break the no-op tool_call loop at the current coordinates: commit to a multi-step directional route toward the nearest unexplored exit and verify movement.

## Returns when

Position has changed by at least 3 tiles or a new map location is reached, or 6 turns have elapsed.

## Instructions

You are triggered when the orchestrator has made 8 or more consecutive tool_calls at the same coordinates with no location or state change. Do not perform further analysis of map rows by hand. Step 1: call get_game_state to confirm position and context. Step 2: call get_map_data once and identify the nearest exit or unexplored passable edge of the current town. Step 3: commit to a straight-line sequence of 4 to 8 directional presses toward that target using press_buttons. Do not interleave tool_calls between presses. Step 4: call get_game_state again. If the position changed, return success with the new coordinates. If it did not change, mark the attempted direction as blocked in process_memory and try the next candidate direction. Never return without issuing at least one press_buttons action.
