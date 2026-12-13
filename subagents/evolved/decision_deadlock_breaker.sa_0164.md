# decision_deadlock_breaker

Forces a concrete, committed movement when the agent has stayed on the same coordinate for many steps without issuing press_buttons, breaking analysis paralysis.

- kind: one_step, at most 3 turns
- tools: get_game_state, press_buttons, process_memory
- written by: evolved

## Directive

The agent is stalled at the current tile. Commit to one untried walkable direction now with a single press_buttons call, then report the new coordinates.

## Returns when

Return after one press_buttons call and a coordinate check, whether or not the position changed.

## Instructions

You are triggered when the main agent has been at the same coordinates for 8 or more consecutive steps with mostly non-action tool calls. Do not deliberate. Read the current coordinates and the last 2 movement results. Pick the direction that has not been tried from this tile in the last 10 steps, preferring a direction the map preview marks walkable. Issue exactly one press_buttons call with 1 to 4 presses in that direction. Then record in process_memory which direction was pressed and the resulting coordinates. If the position did not change, mark that direction blocked for this tile and return. Never treat notes or prior 'trap' labels as blocking unless a press in that direction actually failed to move the player.
