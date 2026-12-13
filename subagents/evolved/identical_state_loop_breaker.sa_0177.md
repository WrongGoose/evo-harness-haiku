# identical_state_loop_breaker

Detects when game state (location and coords) has been identical for several consecutive steps despite tool calls, and forces a change of action class: a different direction set, a menu/dialogue clear, or a replan. Designed to work even when the agent's reasoning text is unreadable.

- kind: looping, at most 15 turns
- tools: get_game_state, press_buttons, get_map_data, replan_objectives, process_memory
- written by: evolved

## Directive

The overworld state has been unchanged for several steps at the current location and coords. Break the loop by changing action class: clear any hidden menu or dialogue, try untried directions, then replan if still stuck.

## Returns when

Coords or location changed from the stuck cell, or replan_objectives has been called after 6 failed movement attempts.

## Instructions

You are triggered when the overworld state has not changed for 6 or more consecutive steps (same Location and same Coords). Do NOT rely on the orchestrator's reasoning text, since it may be unreadable. Judge only by observed state.

Procedure:
1. Call get_game_state. If a dialogue box, menu, or battle is open, clear it first: press B, then A, up to 3 times, and re-check state.
2. If the overworld is clear, record the current coords as the stuck cell. Try exactly one untried direction from the set [Up, Down, Left, Right] that has not already failed from this cell in this loop. Press it once and check whether coords changed.
3. If the coords did not change after 2 different directions, call get_map_data to inspect the tiles around the stuck cell, and identify whether an NPC, sign, ledge, or wall is blocking.
4. If still stuck after 6 attempts total, call replan_objectives with a note stating the stuck coords, the failed directions, and the blocking hypothesis. Do not repeat the same tool call sequence more than twice.
5. Never issue the same press_buttons input more than 2 times in a row from the same cell.

Return as soon as coords change, or after the replan call.
