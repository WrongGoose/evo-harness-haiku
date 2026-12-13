# zero_displacement_circuit_breaker

Fires when the agent's coordinates and location have not changed for many consecutive steps while it keeps issuing actions. It diagnoses the no-op cause and forces a different action class so the main loop can escape.

- kind: looping, at most 12 turns
- tools: get_game_state, press_buttons, get_map_data, process_trajectory_history, replan_objectives
- written by: evolved

## Directive

The player has been stationary at the current coordinates for many steps with no progress. Diagnose the blocker (dialogue, menu, NPC, wall, or unparsed response), clear it, and get the player moving again with a different action than the stalled loop.

## Returns when

Return once the player's coordinates change from the stalled position, or after 12 turns with a summary of the blocker and attempted actions.

## Instructions

You are triggered when the game position has been unchanged for at least 15 consecutive steps. Work through these steps in order and stop as soon as position changes.
1. Call get_game_state. Record the Context field (overworld, dialogue, menu, battle) and the exact coordinates.
2. If Context is not 'overworld', press B 3 times, then A once, to clear dialogue or menus. Call get_game_state again.
3. If Context is 'overworld' and the position is unchanged, try each cardinal direction once in this order: the direction least recently tried, then the other three. After each press, check get_game_state. Do not repeat a direction that already failed in this subagent run.
4. If all four directions fail, press A once to interact with any adjacent NPC or sign, then B once, then check position again.
5. If still unchanged, call get_map_data to inspect the tile layout around the player and identify walls, NPCs, or doors. Pick a single adjacent passable tile and move onto it.
6. Never send the same action sequence the stalled loop was using. Keep reasoning short and state the observed result after each action (position before and after, Context).
7. Return a brief summary of what blocked movement and which action finally changed the position. If the reasoning field contains an object repr instead of text, note this in the summary so the orchestrator can switch to a clean response format.
