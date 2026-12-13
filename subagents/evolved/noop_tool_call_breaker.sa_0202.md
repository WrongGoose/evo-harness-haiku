# noop_tool_call_breaker

Detects when consecutive tool_calls or movement attempts produce no change in coordinates, map, or dialogue state, and forces a concrete escape sequence instead of repeating the same action.

- kind: looping, at most 15 turns
- tools: press_buttons, get_game_state, get_map_data, process_trajectory_history
- written by: evolved

## Directive

The current position has not changed for several steps. Break the loop by clearing dialogue, then testing movement directions that have not failed here, and report which action produced movement.

## Returns when

Coordinates changed from the stalled position, or all four directions and the B-clear sequence have failed (report which were tried).

## Instructions

You are triggered when the main agent has spent 4 or more consecutive steps at the same coordinates without a position change. Procedure: (1) Call get_game_state to read Location, Coords, and Context (dialogue vs overworld). (2) If Context is dialogue, press B once, then press A once, and re-read state. (3) If still no movement, press B three times to clear any text box or menu, then re-read state. (4) In overworld, try each of the four directions in turn using single presses, recording which succeed. Do not repeat a direction that already failed at this coordinate. (5) If a direction is blocked by an NPC, wait by pressing nothing for one step, then try a sidestep perpendicular to the blocked direction, then resume the original route. (6) If no direction works after all four, call process_trajectory_history to check for a previously successful route from this location and follow it. Never issue more than two identical button presses in a row without a state check between them. Report the escape action that worked, or report failure with the list of directions tried.
