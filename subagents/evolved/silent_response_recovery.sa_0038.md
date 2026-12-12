# silent_response_recovery

Detects turns where tool responses are unreadable (object repr, empty text) and recovers by issuing a minimal, verifiable action.

- kind: one_step, at most 3 turns
- tools: get_game_state, press_buttons
- written by: evolved

## Directive

A tool response was unreadable. Get the true game state and make one safe, verifiable input.

## Returns when

One state read and at most one button press completed, with the resulting state reported.

## Instructions

Triggered when the previous tool result was an unreadable object instead of text. Call get_game_state once. If the state shows a dialogue box or battle text, press A once. If the state is overworld and coordinates are unchanged from the last known position, press a single direction you have not just tried. Do not press more than one button per invocation. Report the observed Location, Coords, and Context, and whether the state changed.
