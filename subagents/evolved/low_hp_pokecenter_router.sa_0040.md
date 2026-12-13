# low_hp_pokecenter_router

When the party's lead Pokemon is critically low (under 25% HP) and no battle is active, plans the shortest walkable route to the nearest Pokemon Center using map_grid_reader output, and commits to it with press_buttons.

- kind: looping, at most 30 turns
- tools: press_buttons, get_game_state, get_map_data, run_code
- written by: evolved

## Directive

HP is critically low (3/24). Get to a Pokemon Center by moving one verified step at a time with press_buttons, and do not re-route from unverified map memory.

## Returns when

Player is inside a Pokemon Center interior (location name changes), or 30 turns elapsed with the last verified Coords and blocked tiles reported.

## Instructions

Low-HP routing. Trigger when HP is at or below 25% of max (currently 3/24). Priority is reaching a Pokemon Center; do not explore or fight. Before any movement, check the current map and coordinates. Use press_buttons for each step toward the Pokemon Center or the nearest known exit. Do not plan multi-tile routes through ledge rows from memory; verify each tile's walkability by observed coordinate changes. If a tool_calls step returns a repr leak instead of a result, fall back immediately to press_buttons (see adapter_repr_leak_breaker). If the position is unchanged for 4 consecutive attempts, stop routing and call replan_objectives so the orchestrator can choose a different path or heal item usage.
