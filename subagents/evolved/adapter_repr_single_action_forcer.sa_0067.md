# adapter_repr_single_action_forcer

Fires immediately when the previous turn's reasoning is an unparsed ResponseAdapter repr or when 3+ consecutive turns produce no press_buttons call at the same coordinates. Issues exactly one concrete press_buttons input to break the loop and returns control.

- kind: one_step, at most 3 turns
- tools: get_game_state, press_buttons
- written by: evolved

## Directive

Break the repr-leak loop by sending a real press_buttons batch every turn in the current direction of travel, then check whether Coords changed.

## Returns when

Return after one press_buttons call, reporting the button pressed and the new coordinates. If the coordinates changed, return success; if not, return that the direction is blocked.

## Instructions

Single-action forcer for unparsed responses. When the prior response is an object repr instead of text or an action, do not emit another tool-call-only turn. Immediately issue one press_buttons call that continues the current plan, using the last known direction. Prefer multi-press batches (3-5 presses) over single presses. Check Coords after each batch. Never send more than two consecutive turns without a position-changing press_buttons call. If Coords has not changed in 4 turns, delegate to repr_leak_direct_mover.
