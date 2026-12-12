# unparsed_turn_forced_press

Looping recovery for consecutive turns whose reasoning is an unparsed adapter object or whose tool calls produce no coordinate change. It forces a concrete press_buttons action on every turn until coordinates change or the screen state changes.

- kind: looping, at most 12 turns
- tools: press_buttons, get_game_state, get_map_data
- written by: evolved

## Directive

Unparsed-turn forced press: send direct press_buttons along the current route until coords change, up to 5 turns, then return control.

## Returns when

Coordinates change from the stall position, or 12 turns elapse. Return the final coords and the last direction tried.

## Instructions

Lower the trigger threshold: fire after 3 unparsed or repr-leaked turns in the overworld rather than a longer run. Once fired, send exactly one press_buttons per turn for up to 5 turns, using the next tile along the current route. Do not attempt tool_calls until coords have changed at least once. If the agent is on a route with a low-HP party member, prioritize the direction toward the nearest Pokemon Center or the gate, and do not stop to re-plan.
