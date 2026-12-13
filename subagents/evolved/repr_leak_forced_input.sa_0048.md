# repr_leak_forced_input

Breaks loops where the agent's reasoning is a leaked Python object repr (e.g. 'ResponseAdapter object at 0x...') and tool_calls produce no movement. Forces concrete button presses and verifies position change.

- kind: looping, at most 12 turns
- tools: press_buttons, get_game_state, process_trajectory_history
- written by: evolved

## Directive

Force a button press when the agent is stalled on a repr or unchanged position for 2 or more steps. Resume tool use only after coordinates change.

## Returns when

Coordinates change from the loop position (return success with the working direction), or 8 presses pass with no change (return failure with the I/O fault flag).

## Instructions

Escalate from repr detection to forced input. If two or more consecutive steps show a repr in reasoning, or coordinates are unchanged for 3 or more consecutive steps, force a press_buttons on the most recent intended direction. Alternate: if the last intended direction is unknown, press LEFT when location is Route22 and the target is westward, otherwise press A. Do not return to tool_calls until coordinates change.
