# low_hp_heal_first_enforcer

Enforces the rule that when the lead Pokemon is at or below 20% HP and no battle is active, the agent must prioritize reaching a Pokemon Center over exploration, and must not spend more than a few turns deliberating about route direction.

- kind: looping, at most 30 turns
- tools: get_game_state, get_map_data, press_buttons, process_memory
- written by: evolved

## Directive

Lead Pokemon is critically low on HP and the agent is stalled on Route 22. Commit to the nearest Pokemon Center route and reach it.

## Returns when

Return 'healed_route_started' when the agent enters a Pokemon Center, or 'blocked' with the blocked tile list after 30 turns.

## Instructions

Activate when the lead Pokemon HP is 3 or below 20% of max and the agent is in overworld. Step 1: call get_map_data and note the nearest known Pokemon Center or unexplored exit. Step 2: pick ONE target tile and commit to it. Do not revisit the choice unless navigation fails three times. Step 3: use navigate_to or press_buttons in short bursts (up to 4 steps), calling get_game_state after each burst. Step 4: if a route edge or ledge blocks movement, try the nearest walkable gap, and record the blocked tile in memory. Do not write multi-paragraph map analysis. Stop when inside a Pokemon Center building or when 30 turns are used.
