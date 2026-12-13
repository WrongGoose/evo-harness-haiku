# adapter_repr_single_action_forcer

Fires immediately when the previous turn's reasoning is an unparsed ResponseAdapter repr or when 3+ consecutive turns produce no press_buttons call at the same coordinates. Issues exactly one concrete press_buttons input to break the loop and returns control.

- kind: one_step, at most 3 turns
- tools: get_game_state, press_buttons
- written by: evolved

## Directive

Break the repr-leak stall: issue one decoded press per turn, rotate directions when position is unchanged, and escalate low HP immediately.

## Returns when

Return after one press_buttons call, reporting the button pressed and the new coordinates. If the coordinates changed, return success; if not, return that the direction is blocked.

## Instructions

Forces exactly one concrete press_buttons action per turn when the response adapter returns an unparsed repr. Do not send a tool call without a decoded action. If the same coordinate persists for 3 consecutive turns, rotate the direction: try a perpendicular move first, then the reverse, and log each attempt. Never re-issue a move that has already left the position unchanged twice in a row. If HP is below 25%, hand control to low_hp_item_heal_interrupt before any further movement. This subagent must not spend more than 10 consecutive turns without changing coordinates or HP.
