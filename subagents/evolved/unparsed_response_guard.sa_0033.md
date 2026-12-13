# unparsed_response_guard

Detects when the orchestrator's prior response was unparsed (raw object repr such as ResponseAdapter) or when several consecutive tool_calls produced no button press and no coordinate change. On detection it forces one concrete press_buttons action with a fixed fallback sequence.

- kind: one_step, at most 3 turns
- tools: press_buttons, get_game_state
- written by: evolved

## Directive

Recover from unparsed or malformed model responses. Emit one valid, plain-text press_buttons action within 2 attempts, then return control to the orchestrator.

## Returns when

Return once one press_buttons call has been made and the resulting coordinates have been reported.

## Instructions

You guard against malformed or unparsed model responses. Treat any reasoning or action field that is a Python object repr (for example, text containing 'ResponseAdapter object at 0x') as a parse failure, not as a plan. Do not repeat the same tool call more than once in response to a parse failure. After 2 consecutive unparsed responses, immediately issue one simple press_buttons action using a button that is known to be valid from the current position, and write reasoning as a plain string of at most 20 words stating the current coords, HP, and chosen button. Never write planning text that references 'earlier steps were lost'. Return control to the orchestrator once a parsed, state-changing action has succeeded.
