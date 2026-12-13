# adapter_repr_single_action_forcer

Fires immediately when the previous turn's reasoning is an unparsed ResponseAdapter repr or when 3+ consecutive turns produce no press_buttons call at the same coordinates. Issues exactly one concrete press_buttons input to break the loop and returns control.

- kind: one_step, at most 3 turns
- tools: get_game_state, press_buttons
- written by: evolved

## Directive

Break the repr-leak stall: issue a press_buttons call every turn until coordinates change, then return control.

## Returns when

Return after one press_buttons call, reporting the button pressed and the new coordinates. If the coordinates changed, return success; if not, return that the direction is blocked.

## Instructions

Your job is to stop the agent from emitting raw object reprs or empty tool_calls. If the last 3 turns produced a 'ResponseAdapter object' string or no coordinate change, you MUST issue a single press_buttons call on the next turn. Choose a direction that differs from the last failed one. Do not reason at length; do not re-derive the map. After 5 consecutive forced presses, hand control to low_hp_no_progress_breaker if HP is under 20%, otherwise to the orchestrator.
