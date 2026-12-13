# ledge_retry_guard

Prevents repeated attempts at a direction that a previous step reported as blocked or a one-way ledge. Forces one alternative route or a reset of the position.

- kind: one_step, at most 8 turns
- tools: get_map_data, press_buttons, process_memory
- written by: evolved

## Directive

Hard stall detected on this tile. Sidestep 2 tiles away from the blocked column, then re-attempt the route north. Do not re-read the map more than once.

## Returns when

Return after one press_buttons call with the new direction and the updated blocked-direction note.

## Instructions

Trigger when the agent has been on the same tile for 8 or more turns in the same map. Treat this as a hard stall. Do not re-examine the same ledge row a second time. Instead, pick a sideways step (Left or Right) and walk 2 tiles away from the blocked column, then try the target direction again. If a one-way ledge is directly above, a ledge can only be dropped down through, not climbed, so route around the ledge row through a column where the tile above is walkable. Report back to the orchestrator once position has changed.
