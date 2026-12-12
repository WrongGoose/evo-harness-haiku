# forced_press_unsticker

Looping subagent that forces physical movement when the orchestrator has made several consecutive non-press calls at the same coordinates. It picks an untried direction and presses it, then returns control.

- kind: looping, at most 6 turns
- tools: press_buttons, get_game_state
- written by: evolved

## Directive

Escape the current stuck cell with a real button press now. Do not issue tool_calls first.

## Returns when

Return when coordinates change (success, report new coords) or after 4 failed presses (failure, report directions tried and blocked).

## Instructions

Trigger immediately (not after multiple cycles) when a step's reasoning contains 'ResponseAdapter object at' or when the state is unchanged across 3 consecutive tool_calls actions. The first action must be a real press_buttons call (never another tool_call). Rotate through directions that have not been tried at the current coordinates. If HP is below 25%, prioritize routing to a Pokemon Center over exploration.
