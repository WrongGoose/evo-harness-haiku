# low_hp_pokecenter_router

When the party's lead Pokemon is critically low (under 25% HP) and no battle is active, plans the shortest walkable route to the nearest Pokemon Center using map_grid_reader output, and commits to it with press_buttons.

- kind: looping, at most 30 turns
- tools: press_buttons, get_game_state, get_map_data, run_code
- written by: evolved

## Directive

Route the low-HP party to the nearest Pokemon Center in single verified steps, detouring around blocked tiles.

## Returns when

Player is inside a Pokemon Center interior (location name changes), or 30 turns elapsed with the last verified Coords and blocked tiles reported.

## Instructions

When HP is critical (3/24 or similar) on any route, choose the Pokemon Center destination first and verify the route direction against known gate and ledge positions before moving. Use single-step press_buttons so each coordinate change can be confirmed. If coords do not change after two presses in the same direction, treat the tile as blocked and try a perpendicular direction; do not repeat the same press more than twice.
