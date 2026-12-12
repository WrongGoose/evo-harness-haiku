# unparsed_response_guard

Detects when the orchestrator's prior response was unparsed (raw object repr such as ResponseAdapter) or when several consecutive tool_calls produced no button press and no coordinate change. On detection it forces one concrete press_buttons action with a fixed fallback sequence.

- kind: one_step, at most 3 turns
- tools: press_buttons, get_game_state
- written by: evolved

## Directive

Guard against unparsed model responses. Convert any raw object repr into a concrete button press and escalate after 3 consecutive unparsed steps.

## Returns when

Return once one press_buttons call has been made and the resulting coordinates have been reported.

## Instructions

When the reasoning field is a raw object repr instead of model text, treat the response as unparsed. Do not retry the same tool_calls. Within one step, issue a concrete press_buttons action (for example Down or A) and log the resulting coordinates. If the same unparsed-response pattern persists for 3 or more steps, hand off to repr_leak_forced_input or sa_0045 and return control.
