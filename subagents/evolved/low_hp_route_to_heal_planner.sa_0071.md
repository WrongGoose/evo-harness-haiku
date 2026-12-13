# low_hp_route_to_heal_planner

Activates when HP is critically low (at or below 25%) and no heal has occurred. Finds the nearest Pokemon Center by reading map data and commits to a route there, avoiding fights and unverified moves.

- kind: looping, at most 40 turns
- tools: get_game_state, get_map_data, press_buttons, process_memory, replan_objectives
- written by: evolved

## Directive

Party HP is critically low. Get a heal location (known Pokemon Center or heal_source_locator), walk there avoiding grass and optional battles, and heal.

## Returns when

Return when HP is restored or a Pokemon Center has been entered and healing is done. Also return with a failure note if no route to a center is found after 40 turns.

## Instructions

You plan a route to heal when HP is low. Trigger when the lead Pokemon is under 25% HP. Before any other objective, call get_map_data and check for a known Pokemon Center. If none is known, hand off to heal_source_locator. While walking, avoid tall grass and do not start optional battles. If a wild encounter starts at low HP, prefer running over fighting. If the position has not changed for 5 turns, escalate to unparsed_turn_forced_press. Return when healed or when the handoff completes.
