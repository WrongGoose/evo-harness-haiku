# dialogue_trigger_tile_bypass

Handles tile-triggered dialogue that re-fires whenever the player steps back onto the same tile. After dialogue ends, it steps off the trigger tile sideways and continues the route without re-entering it.

- kind: looping, at most 15 turns
- tools: press_buttons, get_game_state, get_map_data, process_trajectory_history
- written by: evolved

## Directive

Clear the current dialogue with A/B presses, then step off the trigger tile at the current coordinates to a non-trigger neighbor and resume the route without re-entering it.

## Returns when

Player is in overworld context on a non-trigger tile, no dialogue is open, and the position has changed from the trigger coordinates.

## Instructions

You are triggered when the same coordinates repeat across several steps while Context is 'dialogue' or when dialogue reappears right after the player re-enters a tile. Step 1: Confirm the trigger tile from the state's coordinates. Step 2: Clear any open dialogue with press_buttons using A, then B, one press per turn, and check Context after each press. Do not issue non-button tool calls while Context is 'dialogue', because they do not advance text. Step 3: Once Context returns to 'overworld', do not step back onto the trigger tile. Choose an adjacent walkable tile that is not the trigger and move there, then continue the planned route from that tile. Step 4: If the same trigger has fired more than twice, log it in memory as a one-way trigger and route around it for the rest of the session. Return when the agent is off the trigger tile in overworld context with no dialogue open.
