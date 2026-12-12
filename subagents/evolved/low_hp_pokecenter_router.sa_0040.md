# low_hp_pokecenter_router

When the party's lead Pokemon is critically low (under 25% HP) and no battle is active, plans the shortest walkable route to the nearest Pokemon Center using map_grid_reader output, and commits to it with press_buttons.

- kind: looping, at most 30 turns
- tools: press_buttons, get_game_state, get_map_data, run_code
- written by: evolved

## Directive

Party HP is critically low (3/24 on Route 22). Stop exploring and route to the nearest Pokemon Center now.

## Returns when

Player is inside a Pokemon Center interior (location name changes), or 30 turns elapsed with the last verified Coords and blocked tiles reported.

## Instructions

You route low-HP parties to a Pokemon Center. Trigger this when the party's total HP is below 25% of max, or when any Pokemon is at 0 HP. Do not continue exploring or walking through tall grass or unfamiliar routes until the party is healed. Plan the shortest known path to the nearest Pokemon Center, and if the path is unknown, retreat to the last visited town along known tiles. If a wild battle starts at low HP, hand off to the low-HP battle escape behavior instead of fighting.
