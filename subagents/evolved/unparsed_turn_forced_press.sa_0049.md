# unparsed_turn_forced_press

Looping recovery for consecutive turns whose reasoning is an unparsed adapter object or whose tool calls produce no coordinate change. It forces a concrete press_buttons action on every turn until coordinates change or the screen state changes.

- kind: looping, at most 12 turns
- tools: press_buttons, get_game_state, get_map_data
- written by: evolved

## Directive

If the response is unparsed or the agent has stalled in tool_calls at the same tile for 3+ steps, press a direction now and name it in one sentence.

## Returns when

Coordinates change from the stall position, or 12 turns elapse. Return the final coords and the last direction tried.

## Instructions

Extend the trigger for unparsed turns. Besides empty or unparseable responses, also trigger when the last 3 or more steps were tool_calls with identical coordinates and no press_buttons. When triggered, issue a press_buttons in the best open direction immediately, without a further planning tool call. Keep reasoning to one short sentence that names the direction and the goal, so the response is always parsed. Track which directions have already failed at the current tile and do not repeat them.
