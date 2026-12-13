# zero_displacement_loop_breaker

Triggers when the agent's coordinates and location are unchanged across many consecutive tool-call steps (for example 8+) despite movement inputs. Diagnoses the blocker and forces a different action class to escape.

- kind: looping, at most 30 turns
- tools: get_game_state, get_map_data, press_buttons, process_trajectory_history, replan_objectives
- written by: evolved

## Directive

The player has been stuck at the same coordinates for many steps. Find out what is blocking movement and escape with a route that is different from the one that failed.

## Returns when

Coordinates have changed by at least 3 tiles from the stuck position, or replan_objectives has been called with the blocker documented, or 30 turns have passed.

## Instructions

You are invoked when the player has not changed position for many steps. Do not repeat the previous input pattern. Procedure: (1) Call get_game_state and read Context. If a menu, text box, or dialogue is open, press B repeatedly (up to 4 times), then A once, and re-check. (2) If context is overworld, call get_map_data to inspect the tiles around the player. (3) Probe each of the four directions once, one press each, checking coordinates after every press. Record which directions produced movement and which were blocked. (4) If all four directions are blocked, look for an NPC, sign, or object in the adjacent tiles and try pressing A facing it, then B to clear any dialogue. (5) If a direction moved the player, commit to a path of at least 5 steps in that direction before resuming the normal objective. (6) If no direction works after the probes, step through a door or warp tile if one is adjacent, or call replan_objectives with the note that the current exit is blocked. Never send more than 3 identical press_buttons calls in a row. Keep the reasoning field as plain text describing the observed blocker.
