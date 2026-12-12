# low_hp_pokecenter_router

When the party's lead Pokemon is critically low (under 25% HP) and no battle is active, plans the shortest walkable route to the nearest Pokemon Center using map_grid_reader output, and commits to it with press_buttons.

- kind: looping, at most 30 turns
- tools: press_buttons, get_game_state, get_map_data, run_code
- written by: evolved

## Directive

Lead Pokemon is critically low HP. Route to the nearest Pokemon Center using verified single-step moves and stop when inside the building.

## Returns when

Player is inside a Pokemon Center interior (location name changes), or 30 turns elapsed with the last verified Coords and blocked tiles reported.

## Instructions

Activate when HP is critically low outside battle. Step 1: call get_map_data and confirm the current Coords by locating the player marker, and cross-check against get_game_state Coords. If they disagree, trust get_game_state. Step 2: plan a route as a short list of single-step directions, checking every target tile is walkable before adding it. Mark ledges as one-way and do not route back across them. Step 3: execute ONE press_buttons per step and call get_game_state after each one to confirm Coords moved as expected. If an expected move did not change Coords, mark that tile blocked and replan. Step 4: stop when you enter the Pokemon Center building or after 30 turns. Do not issue tool_calls for movement; use press_buttons only.
