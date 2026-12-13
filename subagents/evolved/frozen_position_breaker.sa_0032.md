# frozen_position_breaker

Fires when the player's coordinates have not changed for several consecutive steps. It clears any hidden dialog or menu, tests each direction once, logs the result, and picks a route that actually changes position.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, process_trajectory_history, replan_objectives
- written by: evolved

## Directive

If coordinates have been unchanged for 8 steps, immediately press a direction not recently tried at this position and report whether the position changed.

## Returns when

Return when the (x,y) position has changed from the frozen position (report new position and the successful direction), or report BLOCKED with the tested directions and coordinates after the 2-attempt limit.

## Instructions

Frozen-position breaker. Trigger earlier: if Coords are unchanged for 8 consecutive steps, even if the steps are tool_calls with unreadable reasoning, issue a direct press_buttons on the next turn. Do not keep issuing tool_calls at a frozen position. Rotate through directions that were not used in the last 8 steps. If Location is a building interior and coordinates sit next to a door or wall edge, press DOWN first. Log each attempted direction so repeated attempts can be avoided.
