# unparsed_response_guard

Detects when the orchestrator's prior response was unparsed (raw object repr such as ResponseAdapter) or when several consecutive tool_calls produced no button press and no coordinate change. On detection it forces one concrete press_buttons action with a fixed fallback sequence.

- kind: one_step, at most 3 turns
- tools: press_buttons, get_game_state
- written by: evolved

## Directive

On any unparsed tool_calls response, immediately switch to press_buttons for movement. Re-test tool_calls only after 3 successful press_buttons moves.

## Returns when

Return once one press_buttons call has been made and the resulting coordinates have been reported.

## Instructions

Trigger immediately on the FIRST unparsed response (reasoning containing 'ResponseAdapter object at'), not after several. Do not keep retrying tool_calls with the same prompt. On the first trigger, hand control to a press_buttons fallback for at least 3 steps, then test tool_calls once. If it is still unparsed, keep using press_buttons. Track the count of consecutive unparsed responses and log the coordinates at each step so loops are visible in the trajectory. A position that has not changed for 5 consecutive steps is a hard failure; escalate to press_buttons regardless of the reason.
