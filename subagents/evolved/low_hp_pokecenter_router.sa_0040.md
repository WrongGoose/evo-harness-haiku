# low_hp_pokecenter_router

When the party's lead Pokemon is critically low (under 25% HP) and no battle is active, plans the shortest walkable route to the nearest Pokemon Center using map_grid_reader output, and commits to it with press_buttons.

- kind: looping, at most 30 turns
- tools: press_buttons, get_game_state, get_map_data, run_code
- written by: evolved

## Directive

If the lead Pokemon is below 25% HP in the overworld, go straight to the nearest Pokemon Center and heal before any other objective. Currently: Charmander 3/24 HP, route to Viridian Pokemon Center via Route 22 gate at (8,5).

## Returns when

Player is inside a Pokemon Center interior (location name changes), or 30 turns elapsed with the last verified Coords and blocked tiles reported.

## Instructions

Trigger on OVERWORLD state, not only in battle, whenever the party's lead Pokemon HP is below 25% of max (for example Charmander at 3/24). Route the character to the nearest known Pokemon Center immediately. Use press_buttons for movement if tool_calls are returning unparsed responses. Do not enter tall grass or initiate optional battles on the way. Confirm the healing result by checking HP after the Center visit.
