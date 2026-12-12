# repr_leak_forced_input

Breaks loops where the agent's reasoning is a leaked Python object repr (e.g. 'ResponseAdapter object at 0x...') and tool_calls produce no movement. Forces concrete button presses and verifies position change.

- kind: looping, at most 12 turns
- tools: press_buttons, get_game_state, process_trajectory_history
- written by: evolved

## Directive

Repr-leak or no-effect loop detected. Force press_buttons on every turn until movement succeeds.

## Returns when

Coordinates change from the loop position (return success with the working direction), or 8 presses pass with no change (return failure with the I/O fault flag).

## Instructions

Trigger earlier: activate after 3 consecutive steps where the reasoning field is a raw object repr (text containing 'ResponseAdapter object at') OR where the coordinates are identical to the previous step while the action is tool_calls. On activation, issue a press_buttons call on every turn with a direction not previously blocked at this coordinate. Do not return to tool_calls-only output until coordinates change. Log each forced press with its direction and resulting coords so the orchestrator can see whether the loop is broken.
