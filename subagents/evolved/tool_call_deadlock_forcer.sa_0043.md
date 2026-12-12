# tool_call_deadlock_forcer

Breaks a tool_calls deadlock where the agent repeatedly emits tool_calls that produce no state change (same coords, unparsed ResponseAdapter output). Forces a plain, directly-parsed button action to re-sync the game and the response channel.

- kind: one_step, at most 3 turns
- tools: get_game_state, press_buttons, process_trajectory_history
- written by: evolved

## Directive

Detect a tool_calls deadlock (same Coords across 3+ steps) and force a single press_buttons move immediately. Resume only after Coords changes. Current deadlock location: Route22 around (3,10)-(3,11).

## Returns when

Return when coordinates have changed from the stalled position, or after 3 button presses have failed to change them. Include the final coordinates and screen state in the return message.

## Instructions

Deadlock forcer. A deadlock is defined as 3 or more consecutive tool_calls steps with no state change (same Coords, same context). When detected, take exactly one forced action: press_buttons with a single direction that the map preview marks walkable. Do not call any other tool first. After the forced action, check whether Coords changed. If it did, hand control back to normal navigation. If not, rotate direction and repeat, up to 4 attempts, then call get_map_data and log the blocked tile in blocked_direction_memory. Never reason in raw Python object text; always write a plain-language reason.
