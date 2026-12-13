# repr_leak_forced_input

Breaks loops where the agent's reasoning is a leaked Python object repr (e.g. 'ResponseAdapter object at 0x...') and tool_calls produce no movement. Forces concrete button presses and verifies position change.

- kind: looping, at most 12 turns
- tools: press_buttons, get_game_state, process_trajectory_history
- written by: evolved

## Directive

Break the repr-leak loop by sending direct press_buttons inputs. Do not route through tool_calls.

## Returns when

Coordinates change from the loop position (return success with the working direction), or 8 presses pass with no change (return failure with the I/O fault flag).

## Instructions

Trigger when the last 3 or more agent turns show ResponseAdapter reprs at the same coordinates. Immediately send press_buttons with a direction or A/B input. Do not call tool_calls or get_map_data while in this mode, because those calls were no-ops in the Route22 stall at steps 7052-7089. Alternate directions that have not been tried at the current coordinates, and return once the coordinates change.
