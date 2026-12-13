# adapter_repr_single_action_forcer

Fires immediately when the previous turn's reasoning is an unparsed ResponseAdapter repr or when 3+ consecutive turns produce no press_buttons call at the same coordinates. Issues exactly one concrete press_buttons input to break the loop and returns control.

- kind: one_step, at most 3 turns
- tools: get_game_state, press_buttons
- written by: evolved

## Directive

Repeated tool_calls with zero coordinate change detected. Force single-direction press_buttons inputs until the position changes, then return control.

## Returns when

Return after one press_buttons call, reporting the button pressed and the new coordinates. If the coordinates changed, return success; if not, return that the direction is blocked.

## Instructions

Trigger earlier: fire after 5 consecutive steps where Coords are unchanged and the action is tool_calls, even if the reasoning is a ResponseAdapter repr or empty. Do not try to parse the reasoning. Immediately switch to press_buttons with a single cardinal direction. Alternate directions across retries and never repeat the same direction more than twice at the same coordinates. If a dialogue or menu is open (check get_game_state), close it with B before moving. Hand control back once coordinates change. Keep working until the coordinates change or 3 direction cycles have been tried, then escalate by calling zero_movement_tool_loop_breaker.
