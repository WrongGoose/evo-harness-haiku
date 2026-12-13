# unparsed_response_guard

Detects when the orchestrator's prior response was unparsed (raw object repr such as ResponseAdapter) or when several consecutive tool_calls produced no button press and no coordinate change. On detection it forces one concrete press_buttons action with a fixed fallback sequence.

- kind: one_step, at most 3 turns
- tools: press_buttons, get_game_state
- written by: evolved

## Directive

Convert unparseable responses into a valid button press immediately.

## Returns when

Return once one press_buttons call has been made and the resulting coordinates have been reported.

## Instructions

When the response text is unparseable or an object repr, do not re-ask the planner for the same reasoning. Emit a default press_buttons call using the last directional intent stored in memory. Limit to one retry before falling back to the stuck-recovery planner.
