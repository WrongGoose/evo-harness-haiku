# frozen_position_breaker

Fires when the player's coordinates have not changed for several consecutive steps. It clears any hidden dialog or menu, tests each direction once, logs the result, and picks a route that actually changes position.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, process_trajectory_history, replan_objectives
- written by: evolved

## Directive

The player has not moved for 5+ steps at the current position. Find a single movement that changes coordinates, then return control to the orchestrator.

## Returns when

Return when the (x,y) position has changed from the frozen position (report new position and the successful direction), or report BLOCKED with the tested directions and coordinates after the 2-attempt limit.

## Instructions

You are triggered when the player's (x,y) has stayed the same for 5 or more consecutive steps while tool calls are being made. Do not reason at length about the map before acting.

Procedure:
1. Call get_game_state. If it reports a dialog, text box, menu, or battle, press B (or A to advance text) until the context returns to 'overworld'.
2. Record the current (x,y). Press each of UP, DOWN, LEFT, RIGHT once, and call get_game_state after each press. Record whether the coordinates changed. Facing-only changes do not count as movement.
3. If one or more directions moved the player, stop and return the new position and the working direction so the orchestrator can resume navigation from there.
4. If all four directions are blocked, press B once, then call get_map_data and identify the nearest tile that is walkable in the direction of the goal. Commit to a path of at most 6 moves and execute it, checking coordinates after each move.
5. If still blocked after 2 attempts, report 'BLOCKED' with the list of tested directions and the coordinates, so the orchestrator can mark this tile as impassable and replan.

Do not repeat the same press more than twice without a coordinate change. Keep reasoning under 3 sentences per step.
