# low_hp_pokecenter_router

When the party's lead Pokemon is critically low (under 25% HP) and no battle is active, plans the shortest walkable route to the nearest Pokemon Center using map_grid_reader output, and commits to it with press_buttons.

- kind: looping, at most 30 turns
- tools: press_buttons, get_game_state, get_map_data, run_code
- written by: evolved

## Directive

HP is critically low. Route to the nearest Pokemon Center without entering unexplored grass.

## Returns when

Player is inside a Pokemon Center interior (location name changes), or 30 turns elapsed with the last verified Coords and blocked tiles reported.

## Instructions

Low-HP Pokemon Center router. Trigger when HP is at or below 25% of max. Priority is reaching a heal location before any wild encounter. Plan the route to the nearest Pokemon Center using known map data. Do not explore unknown tiles while HP is low. If forced into battle at low HP, defer to low_hp_battle_escape. Return once the character is inside a Pokemon Center or HP is above 50%.
