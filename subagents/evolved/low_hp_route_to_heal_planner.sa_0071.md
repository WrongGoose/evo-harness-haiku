# low_hp_route_to_heal_planner

Activates when HP is critically low (at or below 25%) and no heal has occurred. Finds the nearest Pokemon Center by reading map data and commits to a route there, avoiding fights and unverified moves.

- kind: looping, at most 40 turns
- tools: get_game_state, get_map_data, press_buttons, process_memory, replan_objectives
- written by: evolved

## Directive

Heal first. Walk to the nearest known Pokemon Center in verified short segments, handing off to the stall forcer if movement stops.

## Returns when

Return when HP is restored or a Pokemon Center has been entered and healing is done. Also return with a failure note if no route to a center is found after 40 turns.

## Instructions

Low-HP route to heal. When HP is below about 25% and the route to a Pokemon Center is known, prioritize the heal over exploration or ledge-searching. Confirm the destination with get_map_data before committing to a long path. Move in short, verified segments of 3 to 5 presses, checking coordinates after each segment. If progress stalls for 3 steps, hand off to zero_motion_input_forcer. Do not plan routes from unverified mental grid maps. Use only tiles confirmed by get_map_data or observed movement.
