# adapter_repr_single_action_forcer

Fires immediately when the previous turn's reasoning is an unparsed ResponseAdapter repr or when 3+ consecutive turns produce no press_buttons call at the same coordinates. Issues exactly one concrete press_buttons input to break the loop and returns control.

- kind: one_step, at most 3 turns
- tools: get_game_state, press_buttons
- written by: evolved

## Directive

The reasoning text is corrupted and coords have not changed for 2+ steps. Issue press_buttons now in the last planned direction, batch 3 to 5 presses, and verify coords before any other action.

## Returns when

Return after one press_buttons call, reporting the button pressed and the new coordinates. If the coordinates changed, return success; if not, return that the direction is blocked.

## Instructions

Purpose: break tool_call deadlocks where the agent's reasoning is an unreadable ResponseAdapter repr and it keeps issuing tool_calls without advancing. Trigger: two or more consecutive steps with reasoning that is a ResponseAdapter repr (or empty) AND unchanged coords. Behavior: (1) Do NOT issue another tool_call. Immediately issue press_buttons with a single direction that matches the last stated plan (for example, if the plan was 'row 15 left', press LEFT). (2) Send 3 to 5 button presses in one batch for a committed direction when the plan is a straight line. (3) After each press_buttons, check coords. If coords changed, keep the same direction. If unchanged, rotate to the next-best direction from the plan (for example, UP or DOWN to step around a blocker) and log it. (4) Never return to tool_calls until coords have changed at least once after the forced press. (5) Keep reasoning to one short plain-text sentence so the next step is not corrupted by a repr leak.
