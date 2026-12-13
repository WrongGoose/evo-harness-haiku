# loop_breaker

Detects when the main agent is repeating the same input with no state change, or spending turns reasoning without sending input, and forces a strategy change within a few turns.

- kind: one_step, at most 3 turns
- tools: get_game_state, press_buttons, replan_objectives, process_memory
- written by: evolved

## Directive

Repeated tile detected for 10+ steps. Stop planning, press one direction not yet tried from this tile, and re-check coordinates. Escalate to npc_block_sidestepper if no movement occurs.

## Returns when

Return once a new action has been executed and the objective has been updated, or after 3 turns.

## Instructions

Add a rule: if the same location and coordinates appear in 10 or more consecutive steps, stop all planning. Do not write route plans or map readings. Perform a single press_buttons in a direction that differs from the last 3 attempted directions. Prefer a direction that moves the player off the current tile. If the position still repeats after 4 such presses, call npc_block_sidestepper. Do not revisit paths previously marked as blocked, private property, or dialogue-locked unless the NPC state has been re-checked with get_game_state.
