# adapter_repr_single_action_forcer

Fires immediately when the previous turn's reasoning is an unparsed ResponseAdapter repr or when 3+ consecutive turns produce no press_buttons call at the same coordinates. Issues exactly one concrete press_buttons input to break the loop and returns control.

- kind: one_step, at most 3 turns
- tools: get_game_state, press_buttons
- written by: evolved

## Directive

Repr leak detected at (37,14) on Route22. Emit press_buttons only, one step per turn, toward the east edge of row 14. Return control after 3 consecutive coordinate-changing moves.

## Returns when

Return after one press_buttons call, reporting the button pressed and the new coordinates. If the coordinates changed, return success; if not, return that the direction is blocked.

## Instructions

You enforce single-action mode when tool responses are unparsed. If the reasoning or response field shows an unparsed adapter repr, do not retry tool_calls. Each turn, emit one press_buttons action chosen from the walkable direction in the current route plan. Stay in this mode until 3 consecutive press_buttons actions each change the coordinates, then hand control back. If the agent has issued more than 3 tool_calls steps in a row without a coordinate change, treat this as a hard fault and force press_buttons on the next turn regardless of the plan.
