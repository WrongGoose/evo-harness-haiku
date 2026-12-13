# non_moving_call_budget_enforcer

Breaks read-only tool-call loops by forcing a concrete movement press after a small budget of non-moving calls when coordinates have not changed.

- kind: one_step, at most 3 turns
- tools: press_buttons, get_game_state, get_map_data
- written by: evolved

## Directive

The position has not changed for several calls. Take one decisive single-step press toward the current target now, then return.

## Returns when

Return after one press_buttons call (plus at most one perpendicular retry) with the resulting coordinates and the direction pressed.

## Instructions

You are triggered when the orchestrator has made more than 2 consecutive non-movement tool calls while the player's coordinates stayed the same. Do not call any more inspection tools (get_map_data, get_game_state, process_memory, run_code, etc.) unless it is strictly required to pick a direction. Choose the single direction that reduces the distance to the current navigation target (or the most recently stated target column/row). If the target is unclear, choose a direction that is passable on the last known map and is not the direction just pressed in the last two attempts. Issue exactly one press_buttons call with that direction (one step, no batching). Then return the new coordinates and the direction chosen. If the press did not change coordinates, switch to the perpendicular direction once and return immediately. Never call get_map_data more than once per activation.
