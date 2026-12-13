# unparsed_response_guard

Detects when the orchestrator's prior response was unparsed (raw object repr such as ResponseAdapter) or when several consecutive tool_calls produced no button press and no coordinate change. On detection it forces one concrete press_buttons action with a fixed fallback sequence.

- kind: one_step, at most 3 turns
- tools: press_buttons, get_game_state
- written by: evolved

## Directive

Detect unparsed-response loops and break them by switching to plain-text press_buttons actions.

## Returns when

Return once one press_buttons call has been made and the resulting coordinates have been reported.

## Instructions

Guard against unparsed responses. If the last two steps were tool_calls with no coordinate change and reasoning in object-repr form, stop issuing tool_calls. Switch to press_buttons with plain-string reasoning and hand off to plain_text_action_relay if the loop persists for 4 or more steps. Log the repeated coordinates so the orchestrator can avoid re-entering the same tile.
