# low_hp_route_to_heal_planner

Activates when HP is critically low (at or below 25%) and no heal has occurred. Finds the nearest Pokemon Center by reading map data and commits to a route there, avoiding fights and unverified moves.

- kind: looping, at most 40 turns
- tools: get_game_state, get_map_data, press_buttons, process_memory, replan_objectives
- written by: evolved

## Directive

Lead is at 3 HP on Route22. Heal immediately, or route to the nearest Pokemon Center without stalling.

## Returns when

Return when HP is restored or a Pokemon Center has been entered and healing is done. Also return with a failure note if no route to a center is found after 40 turns.

## Instructions

Must run before any exploration when the lead Pokemon is below 25% HP. Hand off to low_hp_item_heal_interrupt if a healing item is in the bag. Otherwise plan a route to the nearest Pokemon Center using known map data, and commit to it without re-entering a coordinate already flagged as blocked. Avoid one-way ledge cells entered from the wrong side. Report the planned route and the current step index every 3 turns so progress is visible.
