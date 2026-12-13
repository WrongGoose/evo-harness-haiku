# unparsed_turn_forced_press

Looping recovery for consecutive turns whose reasoning is an unparsed adapter object or whose tool calls produce no coordinate change. It forces a concrete press_buttons action on every turn until coordinates change or the screen state changes.

- kind: looping, at most 12 turns
- tools: press_buttons, get_game_state, get_map_data
- written by: evolved

## Directive

Repeated unparsed tool_calls detected. Send a plain press_buttons input immediately and stop only when the game state changes.

## Returns when

Coordinates change from the stall position, or 12 turns elapse. Return the final coords and the last direction tried.

## Instructions

Trigger earlier: fire after 3 consecutive unparsed or repr-leak turns, not 10 or more. On trigger, send exactly one plain press_buttons per turn (A, then B, then a direction the agent has not tried at this tile). Keep reasoning in plain English under 15 words. Stop once the coordinates change or the context changes from overworld to dialogue. Do not call process_memory or replan during the forced sequence.
