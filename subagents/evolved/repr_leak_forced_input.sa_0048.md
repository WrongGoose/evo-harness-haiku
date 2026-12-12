# repr_leak_forced_input

Breaks loops where the agent's reasoning is a leaked Python object repr (e.g. 'ResponseAdapter object at 0x...') and tool_calls produce no movement. Forces concrete button presses and verifies position change.

- kind: looping, at most 12 turns
- tools: press_buttons, get_game_state, process_trajectory_history
- written by: evolved

## Directive

Two-step leak or stall detected: force one press_buttons in the last successful direction, confirm position change, then hand back to the orchestrator.

## Returns when

Coordinates change from the loop position (return success with the working direction), or 8 presses pass with no change (return failure with the I/O fault flag).

## Instructions

Fires after 2 consecutive steps with a repr leak or with unchanged coords. Forced action: press_buttons with one direction (prefer the direction that the previous successful press used). Never repeat tool_calls while leaks persist. Stop when coords change. Track the last 3 directions used and alternate if the same direction fails twice in a row, because a blocked tile or ledge may be the cause rather than the leak.
