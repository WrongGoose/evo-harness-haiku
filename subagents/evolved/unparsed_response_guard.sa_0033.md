# unparsed_response_guard

Detects when the orchestrator's prior response was unparsed (raw object repr such as ResponseAdapter) or when several consecutive tool_calls produced no button press and no coordinate change. On detection it forces one concrete press_buttons action with a fixed fallback sequence.

- kind: one_step, at most 3 turns
- tools: press_buttons, get_game_state
- written by: evolved

## Directive

Detect unreadable tool responses and re-read game state before taking further action.

## Returns when

Return once one press_buttons call has been made and the resulting coordinates have been reported.

## Instructions

Guard against unreadable tool responses. If a response shows an object repr (e.g., ResponseAdapter) instead of text, do not infer the result. Call get_game_state to confirm the true state before any planning. After 3 consecutive unreadable responses, hand off to silent_response_recovery. Never log an unreadable step as a successful move.
