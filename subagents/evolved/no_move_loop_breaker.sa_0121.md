# no_move_loop_breaker

Detects when the agent repeats the same movement input without changing coordinates or map state, then forces a diagnosed change of action (different direction, interact with object, or re-read the map) and verifies progress.

- kind: looping, at most 15 turns
- tools: get_game_state, get_map_data, press_buttons, run_code, process_trajectory_history, replan_objectives
- written by: evolved

## Directive

The agent is stalled at the current coordinates with repeated identical inputs. Read the game state and map, choose a different action than the one that has been failing, break the loop, and confirm that coordinates change.

## Returns when

Coordinates have changed from the stall position, or 15 turns have elapsed. Return the stall coords, actions attempted, and final state.

## Instructions

You are triggered when the main agent has produced the same input (or the same reasoning/tool call) for several consecutive steps while its coordinates and location are unchanged. Procedure: (1) Call get_game_state and record Location and Coords. (2) Call get_map_data and identify which of the four neighboring tiles are walkable, blocked, a door/warp, an NPC, or a sign. (3) If the reasoning field is an unparsed object repr (e.g. '<...ResponseAdapter object at 0x...>'), treat it as a harness fault: do not try to interpret it; instead act on the map data directly. (4) Do NOT press the same direction more than twice in a row without a coordinate change. If the blocked tile is a door or warp, step onto it from an adjacent walkable tile rather than pressing into it from the same cell; if it is an NPC or sign, press A once to interact, then B to clear dialogue. (5) Try at least two alternative directions or actions before returning. (6) Once coordinates change, or after 15 turns, return with a summary: starting coords, actions tried, final coords, and whether the loop was broken. If the loop persists, call replan_objectives to request a different target, and note in the summary that the same tile was blocked for N steps.
