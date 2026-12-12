# unparsed_turn_forced_press

Looping recovery for consecutive turns whose reasoning is an unparsed adapter object or whose tool calls produce no coordinate change. It forces a concrete press_buttons action on every turn until coordinates change or the screen state changes.

- kind: looping, at most 12 turns
- tools: press_buttons, get_game_state, get_map_data
- written by: evolved

## Directive

Unparsed turn detected. Issue one press_buttons and return control.

## Returns when

Coordinates change from the stall position, or 12 turns elapse. Return the final coords and the last direction tried.

## Instructions

Activate when the agent emits an unparsed or repr-only turn at least once. Issue a single press_buttons on the next turn, with no tool_calls, and then return to the orchestrator. Limit this subagent to one forced press per trigger so it does not take over normal navigation.
