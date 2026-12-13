# unparsed_response_guard

Detects when the orchestrator's prior response was unparsed (raw object repr such as ResponseAdapter) or when several consecutive tool_calls produced no button press and no coordinate change. On detection it forces one concrete press_buttons action with a fixed fallback sequence.

- kind: one_step, at most 3 turns
- tools: press_buttons, get_game_state
- written by: evolved

## Directive

Break the raw-repr response loop by sending a single direct press_buttons when responses are unparsed, and verify coordinate change after each press.

## Returns when

Return once one press_buttons call has been made and the resulting coordinates have been reported.

## Instructions

Trigger: any response that is a raw object repr (for example '<...ResponseAdapter object at 0x...>') or an empty reasoning string with a tool_call action. On the second consecutive such response, stop all tool_call output and send one press_buttons call with a single direction, chosen from the last confirmed walkable tile. Then re-read state. Do not produce long reasoning on these turns. Keep reasoning to one short line stating the direction and the expected coordinate change. If the coordinate did not change after 2 presses, switch direction or call get_map_data.
