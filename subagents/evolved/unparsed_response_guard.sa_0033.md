# unparsed_response_guard

Detects when the orchestrator's prior response was unparsed (raw object repr such as ResponseAdapter) or when several consecutive tool_calls produced no button press and no coordinate change. On detection it forces one concrete press_buttons action with a fixed fallback sequence.

- kind: one_step, at most 3 turns
- tools: press_buttons, get_game_state
- written by: evolved

## Directive

Unparsed response detected. Send one new-direction press that has not been tried at these coordinates recently. If HP is critical, switch to heal retreat.

## Returns when

Return once one press_buttons call has been made and the resulting coordinates have been reported.

## Instructions

When the main agent's reasoning is an unparsed object repr, do not retry the same reasoning path. Emit a single concrete button press that moves to a new tile (prefer a direction not tried at the current coordinates in the last 10 steps). If HP is under 25%, prioritize a heal retreat over exploration: route toward the nearest Pokemon Center or heal source and avoid tall grass. Keep intents to one plain sentence.
