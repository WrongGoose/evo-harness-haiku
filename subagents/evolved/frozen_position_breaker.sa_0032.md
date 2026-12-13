# frozen_position_breaker

Fires when the player's coordinates have not changed for several consecutive steps. It clears any hidden dialog or menu, tests each direction once, logs the result, and picks a route that actually changes position.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, process_trajectory_history, replan_objectives
- written by: evolved

## Directive

Frozen position detected (5+ steps unchanged). Break the pattern with a different-direction step, then replan if still frozen.

## Returns when

Return when the (x,y) position has changed from the frozen position (report new position and the successful direction), or report BLOCKED with the tested directions and coordinates after the 2-attempt limit.

## Instructions

Fire when coordinates are identical across 5 or more consecutive steps, regardless of the reasoning text. On trigger, stop the current plan. Read the game state and identify which direction was blocked. Take one step in a different direction that is walkable. If no progress happens within 3 more steps, call replan_objectives with the note 'stuck at (x,y), NPC or wall blocking, need alternate route'.
