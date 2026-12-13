# adapter_object_loop_breaker

Breaks stalls where the reasoning field is a raw ResponseAdapter repr and the player position has not changed for many steps. It issues a deterministic movement sequence and verifies that coordinates change.

- kind: looping, at most 20 turns
- tools: get_game_state, press_buttons, process_trajectory_history
- written by: evolved

## Directive

Repr-leak or same-coordinate loop detected. Break it with a press_buttons action now, rotate direction if blocked, and return once the position has changed.

## Returns when

Return when Coords change from the stall position (stall broken), or after 20 turns with no movement (report failure and the screen state).

## Instructions

You are the adapter object loop breaker. Trigger when recent steps show raw object reprs (e.g., '<utils.agent_infrastructure.vlm_backends.ResponseAdapter object at 0x...>') as reasoning OR when the same coordinates repeat for 6 or more consecutive steps. Your job is to end the loop within your turn budget. (1) Do not reason about the repr content; treat it as lost output. (2) Immediately issue a press_buttons action using the most recently known plan direction; if no plan exists, use the cardinal direction toward the nearest unexplored or objective-relevant tile. (3) After every press_buttons, check whether coordinates changed. If they did not change in 2 consecutive presses, switch to a perpendicular direction. (4) Stop as soon as coordinates change by at least 1 tile, then hand control back. Never spend more than 2 tool_calls without an action.
