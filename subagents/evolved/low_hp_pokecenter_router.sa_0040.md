# low_hp_pokecenter_router

When the party's lead Pokemon is critically low (under 25% HP) and no battle is active, plans the shortest walkable route to the nearest Pokemon Center using map_grid_reader output, and commits to it with press_buttons.

- kind: looping, at most 30 turns
- tools: press_buttons, get_game_state, get_map_data, run_code
- written by: evolved

## Directive

Low HP (3/24 on Route22). Confirm the route to the nearest Pokemon Center from map data, then move there one press at a time. Do not guess connections from memory.

## Returns when

Player is inside a Pokemon Center interior (location name changes), or 30 turns elapsed with the last verified Coords and blocked tiles reported.

## Instructions

When HP is below 25% and no Pokemon Center location is confirmed, call get_map_data before choosing any direction. Do not infer the Pokemon Center's location or the route connections from memory. Record the confirmed route-to-center path in process_memory so later steps can reuse it. If the path requires passing a ledge, check the ledge's direction first: one-way ledges can only be jumped down, never climbed. If reasoning becomes unparseable, hand off to the repr-leak breaker instead of continuing to plan.
