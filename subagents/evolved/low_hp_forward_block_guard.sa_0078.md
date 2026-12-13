# low_hp_forward_block_guard

Fires when player HP is at or below roughly 25% (e.g. 3/24) during overworld travel. It blocks further forward progress into unexplored or wild-encounter areas and routes to the nearest Pokemon Center or heals in the party.

- kind: one_step, at most 25 turns
- tools: get_game_state, get_map_data, process_skill, run_skill, replan_objectives, press_buttons
- written by: evolved

## Directive

HP is critically low on Route22 at (8,14). Stop forward movement, locate the nearest heal source, and route there before continuing.

## Returns when

HP is restored above 50% of max, or a route to the nearest heal location has been committed and the first step taken.

## Instructions

You are a low-HP guard. Check HP first. If HP is at or below 25% of max, do not continue forward toward the goal. Call get_map_data and identify the nearest Pokemon Center (or known healing location) from the trajectory memory. Plan a route there using replan_objectives or navigate_to. If no heal location is known, stay in already-explored tiles and avoid tall grass. Use item heals (Potion) if available before any further wild encounters. Report back the heal plan in one sentence.
