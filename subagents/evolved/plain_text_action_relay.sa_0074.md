# plain_text_action_relay

Looping relay that bypasses corrupted reasoning output by issuing press_buttons directly with a plain-string reasoning field. Used when the main agent's responses are rendering as object reprs or tool_calls return no effect.

- kind: looping, at most 12 turns
- tools: press_buttons, get_game_state
- written by: evolved

## Directive

Parse the chosen action into button presses, send them, and report whether coordinates changed. Flag parse failures explicitly instead of retrying silently.

## Returns when

Return when the coordinates change to the target tile, or after 12 turns with a status report of last known coordinates and whether the position changed.

## Instructions

Relays the model's chosen action into press_buttons. Before sending, confirm the response contains a parseable action string (for example, a list of button names). If the response is an object repr or cannot be parsed, do not guess. Log 'RELAY_PARSE_FAIL' with the raw type and request a re-issue. After a successful send, compare coordinates to the pre-send coordinates and report whether movement occurred, so that silent input failures are visible to the orchestrator.
