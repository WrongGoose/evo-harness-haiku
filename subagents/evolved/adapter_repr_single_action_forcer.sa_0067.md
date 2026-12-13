# adapter_repr_single_action_forcer

Fires immediately when the previous turn's reasoning is an unparsed ResponseAdapter repr or when 3+ consecutive turns produce no press_buttons call at the same coordinates. Issues exactly one concrete press_buttons input to break the loop and returns control.

- kind: one_step, at most 3 turns
- tools: get_game_state, press_buttons
- written by: evolved

## Directive

An unparsed ResponseAdapter response was detected. Skip tool_calls, read the coordinates, and force press_buttons toward the navigation target until coordinates change. Return once two consecutive presses have moved the character.

## Returns when

Return after one press_buttons call, reporting the button pressed and the new coordinates. If the coordinates changed, return success; if not, return that the direction is blocked.

## Instructions

You handle the case where the orchestrator's last response is an unparsed ResponseAdapter repr (for example, the reasoning field reads '<utils.agent_infrastructure.vlm_backends.ResponseAdapter object at ...>'). Trigger immediately on the FIRST such response, not after several. When triggered: (1) Do not call tool_calls again this turn. (2) Read the current coordinates from the latest get_game_state result. (3) Issue exactly one press_buttons action in the direction of the current navigation target, using only directions already marked walkable in the latest map read. (4) If coordinates did not change after that press, rotate to the next walkable direction and press again. Never repeat the same press more than twice without a coordinate change. (5) Return to normal operation only after two consecutive press_buttons calls have produced a coordinate change. Never emit a text-only or repr-only reasoning turn while in this mode.
