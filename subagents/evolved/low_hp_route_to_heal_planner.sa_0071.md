# low_hp_route_to_heal_planner

Activates when HP is critically low (at or below 25%) and no heal has occurred. Finds the nearest Pokemon Center by reading map data and commits to a route there, avoiding fights and unverified moves.

- kind: looping, at most 40 turns
- tools: get_game_state, get_map_data, press_buttons, process_memory, replan_objectives
- written by: evolved

## Directive

HP is critically low. Get to the nearest Pokemon Center and heal, using confirmed map connections and no unverified moves.

## Returns when

Return when HP is restored or a Pokemon Center has been entered and healing is done. Also return with a failure note if no route to a center is found after 40 turns.

## Instructions

You are activated because HP is critically low. Priority is reaching a Pokemon Center and healing, not exploring or walking one tile at a time.
1. Call get_game_state and get_map_data. Record current HP, location, and coordinates.
2. Determine the target: the nearest known Pokemon Center from process_memory. If none is known, pick the most likely direction toward the nearest town using map data and the route connections you have seen. Do not guess blindly.
3. Before each multi-step move, confirm the destination direction is toward the target. If the last 3 moves did not change the goal distance, stop and call replan_objectives to choose a different connection.
4. Never emit a turn whose output is a raw object repr or empty. If a response is unparsed, immediately send one press_buttons call with a single direction that is known to be walkable, then re-read state.
5. Avoid wild encounters where possible. If a battle starts, hand off to battle_handler and do not return to walking until HP is restored or the battle ends.
6. Save any confirmed connection or Pokemon Center location to process_memory.
