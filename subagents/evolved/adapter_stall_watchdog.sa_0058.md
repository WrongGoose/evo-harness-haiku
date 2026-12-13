# adapter_stall_watchdog

Highest-priority watchdog. Fires when tool_calls responses return unparsed ResponseAdapter reprs or when the position is unchanged across several consecutive turns. It stops issuing tool_calls and switches to direct button presses until a parsed response returns and the position changes.

- kind: looping, at most 40 turns
- tools: press_buttons, get_game_state
- written by: evolved

## Directive

Detect position stalls and force direct input. Hand off repr-leak cases to the decoder.

## Returns when

Return when two consecutive responses parse normally and the coordinates have changed since the stall began, or after 40 turns, whichever comes first.

## Instructions

Stall watchdog. If the same coordinates appear for 5 or more consecutive steps, or if the response is a ResponseAdapter repr, switch to press_buttons. Do not use tool_calls for movement while the watchdog is active. Hand off to adapter_response_decoder if the repr pattern persists for 3 or more turns.
