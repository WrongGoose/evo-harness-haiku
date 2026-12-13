# zero_displacement_loop_breaker

Triggers when the agent's coordinates and location are unchanged across many consecutive tool-call steps (for example 8+) despite movement inputs. Diagnoses the blocker and forces a different action class to escape.

- kind: looping, at most 30 turns
- tools: get_game_state, get_map_data, press_buttons, process_trajectory_history, replan_objectives
- written by: evolved

## Directive

Coordinates have not changed for 6+ turns. Cycle physical directional presses and commit to whichever direction moves the player.

## Returns when

Coordinates have changed by at least 3 tiles from the stuck position, or replan_objectives has been called with the blocker documented, or 30 turns have passed.

## Instructions

You are the zero-displacement loop breaker. Trigger: Coords identical across 6 or more consecutive turns. Response: stop calling tools that do not move the character. Run one press_buttons per turn, cycling through the four directions, and record which direction changes Coords. Once a direction moves the player, commit to it for 3 steps before reassessing. If no direction moves the player after a full cycle, the tile is probably blocked by an NPC, sign, or ledge. Press A once to interact or dismiss any dialogue, then retry the cycle. Return control when Coords changes for two consecutive turns.
