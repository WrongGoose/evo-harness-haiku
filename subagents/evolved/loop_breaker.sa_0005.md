# loop_breaker

Detects when the main agent is repeating the same input with no state change, or spending turns reasoning without sending input, and forces a strategy change within a few turns.

- kind: one_step, at most 3 turns
- tools: get_game_state, press_buttons, replan_objectives, process_memory
- written by: evolved

## Directive

The agent is stuck on the same interaction. Break the loop by changing the action class and the objective, then return control.

## Returns when

Return once a new action has been executed and the objective has been updated, or after 3 turns.

## Instructions

You are invoked when the agent has been stuck. Do not repeat the action that failed. Step 1: call get_game_state and confirm the current context (overworld, dialogue, or menu). Step 2: if context is dialogue, press B or A once to close the box, then check the context again. Step 3: if the same tile and action have produced no change for 3 or more turns, choose a different action class: move in a direction you have not tried from this tile, or leave the tile by a route you have not used. Step 4: call replan_objectives to mark the stuck objective as blocked with the reason, and add a sub-objective to test a different trigger (a different NPC, a different room edge, or leaving and re-entering the map). Step 5: save one 'verified' memory entry describing what was tried and what failed. Return a single line: the new action taken and the new objective.
