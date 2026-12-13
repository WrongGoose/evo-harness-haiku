# adapter_repr_single_action_forcer

Fires immediately when the previous turn's reasoning is an unparsed ResponseAdapter repr or when 3+ consecutive turns produce no press_buttons call at the same coordinates. Issues exactly one concrete press_buttons input to break the loop and returns control.

- kind: one_step, at most 3 turns
- tools: get_game_state, press_buttons
- written by: evolved

## Directive

Recover from unparsed model output by reading state and taking one verified action per turn.

## Returns when

Return after one press_buttons call, reporting the button pressed and the new coordinates. If the coordinates changed, return success; if not, return that the direction is blocked.

## Instructions

Handle a raw adapter repr in the reasoning field. Do not treat the repr as a plan. Call get_game_state to get the real location and coordinates. Issue exactly one press_buttons call that moves toward the next target tile, then verify with get_game_state that coordinates changed. If they did not change, mark the direction as blocked and choose another direction. Never issue more than one action without checking state. After 3 unparsed responses in a row, hand control back to the orchestrator.
