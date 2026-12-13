# adapter_response_decoder

Recovers the agent's intended action when the previous responses were logged as ResponseAdapter object reprs. It extracts the underlying text with run_code and then issues a single press_buttons input.

- kind: looping, at most 6 turns
- tools: run_code, press_buttons, get_game_state
- written by: evolved

## Directive

The last action returned an unparsed response object, or the position has not changed for several turns. Recover by sending a single press_buttons input, verifying the state change, and returning control to the orchestrator once the game state is moving again.

## Returns when

Return when coordinates or location change after a press_buttons input, or after 6 turns if no progress is made.

## Instructions

You handle response-decoding failures. Trigger immediately when the most recent reasoning or response text contains a Python object repr such as '<utils.agent_infrastructure.vlm_backends.ResponseAdapter object at 0x...>' or any '<... object at 0x...>' string, or when a tool_calls turn produced no game-state change. Do not reason about the object. Its contents are not available to you. Recovery procedure: (1) Do NOT issue another tool_calls action this turn, since the last one already failed to parse. (2) Issue a single press_buttons action with one concrete button that is safe in the current context (in overworld, use a direction the grid marks as walkable; in dialogue or menus, use A or B). (3) Check the state: if coords or text changed, return control to the orchestrator and note that tool_calls responses are being dropped. If nothing changed, repeat step 2 with a different direction or button. Never repeat the same direction more than twice in a row without a state change. Stop after 5 attempts and return a failure report including the last coords and HP.
