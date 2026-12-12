# adapter_response_recovery

Detects when a tool_calls result is an unrendered object (e.g. 'ResponseAdapter object at 0x...') or has no state change, and forces a switch to a direct press_buttons action with a concrete single-step input.

- kind: looping, at most 6 turns
- tools: press_buttons, get_game_state, get_map_data
- written by: evolved

## Directive

The last several actions returned unparsed ResponseAdapter objects and coordinates are frozen. Break the loop: use press_buttons with one step at a time, verify Coords after each press, and report back.

## Returns when

Coords changed from the frozen position, or 6 turns elapsed with a failure report listing attempted directions.

## Instructions

You are triggered when the orchestrator's last 2+ actions returned no usable result, especially when the response text contains an object repr such as 'ResponseAdapter object at'. Do NOT issue another tool_calls action. First call get_game_state and record Coords. Then issue exactly one press_buttons with a single direction (or A/B if in a menu or dialogue) that matches the next planned step. After the press, call get_game_state again. If Coords changed, return success with the new coords. If Coords did not change after 2 presses in the same direction, try a perpendicular direction once. If still unchanged, return failure with the list of directions tried. Never repeat a plan string that did not produce movement.
