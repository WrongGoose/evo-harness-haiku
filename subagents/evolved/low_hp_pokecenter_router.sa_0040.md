# low_hp_pokecenter_router

When the party's lead Pokemon is critically low (under 25% HP) and no battle is active, plans the shortest walkable route to the nearest Pokemon Center using map_grid_reader output, and commits to it with press_buttons.

- kind: looping, at most 30 turns
- tools: press_buttons, get_game_state, get_map_data, run_code
- written by: evolved

## Directive

HP is critically low. Commit to a movement route toward the nearest Pokemon Center now and produce at least one movement press per activation.

## Returns when

Player is inside a Pokemon Center interior (location name changes), or 30 turns elapsed with the last verified Coords and blocked tiles reported.

## Instructions

When HP is at or below 25% of max and the player is outdoors, route to the nearest Pokemon Center first, before any exploration. Act on the first reasonable path rather than re-deliberating it each step. Keep the route in a single commitment: choose a direction, move in it with press_buttons, and check coordinates every 3 to 4 presses. If the route is blocked by a ledge or wall, switch to a perpendicular direction instead of re-analyzing. Do not stay in place while HP is low. Each activation should produce at least one movement press.
