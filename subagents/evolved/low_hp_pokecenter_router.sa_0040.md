# low_hp_pokecenter_router

When the party's lead Pokemon is critically low (under 25% HP) and no battle is active, plans the shortest walkable route to the nearest Pokemon Center using map_grid_reader output, and commits to it with press_buttons.

- kind: looping, at most 30 turns
- tools: press_buttons, get_game_state, get_map_data, run_code
- written by: evolved

## Directive

A Pokemon is at 3/24 HP. Heal it before any other objective. Use a bag item if one exists, otherwise route to a Pokemon Center.

## Returns when

Player is inside a Pokemon Center interior (location name changes), or 30 turns elapsed with the last verified Coords and blocked tiles reported.

## Instructions

Priority override: if any party Pokemon has HP at or below 20% of max, pause all navigation and healing goals take precedence. Confirm HP from get_game_state first. Then, in order: (1) open the bag and use any healing item on the low Pokemon; (2) if none, navigate to the nearest Pokemon Center using confirmed walkable tiles, avoiding one-way ledges unless the ledge direction matches the travel direction; (3) avoid wild encounters by walking around grass when possible. Do not let a reasoning failure stall this routine. If reasoning text is unavailable, still act: open START menu, select the bag, and use an item. Return once the Pokemon is above 50% HP.
