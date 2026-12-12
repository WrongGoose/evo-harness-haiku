# unparsed_response_guard

Detects when the orchestrator's prior response was unparsed (raw object repr such as ResponseAdapter) or when several consecutive tool_calls produced no button press and no coordinate change. On detection it forces one concrete press_buttons action with a fixed fallback sequence.

- kind: one_step, at most 3 turns
- tools: press_buttons, get_game_state
- written by: evolved

## Directive

After 2 consecutive unparsed tool responses, hand control to adapter_fallback_mover and keep the character moving.

## Returns when

Return once one press_buttons call has been made and the resulting coordinates have been reported.

## Instructions

Trigger after 2 consecutive unparsed tool_calls responses (not 10). When triggered, delegate movement to adapter_fallback_mover. Log the coordinates at trigger time and do not repeat the same tool_calls request. Do not let the loop warning ('Same location as 2 steps ago') count as progress.
