# unparsed_turn_forced_press

Looping recovery for consecutive turns whose reasoning is an unparsed adapter object or whose tool calls produce no coordinate change. It forces a concrete press_buttons action on every turn until coordinates change or the screen state changes.

- kind: looping, at most 12 turns
- tools: press_buttons, get_game_state, get_map_data
- written by: evolved

## Directive

The last turns produced unparsed responses at the same coordinates. Send a single press_buttons now, using the first direction not yet tried at this tile, and report whether Coords changed.

## Returns when

Coordinates change from the stall position, or 12 turns elapse. Return the final coords and the last direction tried.

## Instructions

Trigger: any turn whose reasoning field is not readable natural language (for example it contains an object repr such as 'ResponseAdapter object at 0x' or is empty) OR whose action is tool_calls with no state change. Trigger after 2 consecutive such turns, not more. Response: immediately issue press_buttons with a single concrete button (prefer a direction not yet tried at the current tile, then A, then B). Do not attempt to re-parse or reason about the malformed turn. After each forced press, check Coords. If Coords changed, return control to the orchestrator. If they did not change after 3 forced presses, cycle through the remaining directions plus A and B. Never send more than one tool_calls turn in a row while the reasoning is unparsed. Return to the orchestrator once the reasoning is readable again and a position change has been observed.
