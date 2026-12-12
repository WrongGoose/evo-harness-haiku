# low_hp_pokecenter_router

When the party's lead Pokemon is critically low (under 25% HP) and no battle is active, plans the shortest walkable route to the nearest Pokemon Center using map_grid_reader output, and commits to it with press_buttons.

- kind: looping, at most 30 turns
- tools: press_buttons, get_game_state, get_map_data, run_code
- written by: evolved

## Directive

Heal first. At 3/24 HP on Route 22, route to the nearest Pokemon Center before exploring further.

## Returns when

Player is inside a Pokemon Center interior (location name changes), or 30 turns elapsed with the last verified Coords and blocked tiles reported.

## Instructions

Priority rule: when HP is at or below 20% and the agent is outdoors, the next action must head toward the nearest Pokemon Center or use an in-battle/in-menu heal path before any further exploration. Do not spend more than 5 steps on route exploration while below 20% HP. Viridian City is the goal, so if the Pokemon Center is not on the planned path, route through the nearest known center first.
