# identical_state_loop_breaker

Detects when the same location and coordinates persist across many consecutive steps with no movement or state change, and forces a different concrete action (a new direction, a menu exit, or a replan) instead of repeating the last tool call.

- kind: looping, at most 15 turns
- tools: get_game_state, press_buttons, replan_objectives, process_trajectory_history
- written by: evolved

## Directive

The agent has repeated the same tool call at the same coordinates for 5+ steps. Break the loop by changing direction or context and confirm movement.

## Returns when

Coordinates changed from the stuck position, OR a replan was requested after three failed direction attempts.

## Instructions

You are triggered when the agent has produced 5 or more consecutive steps with identical Location and Coords. Do not repeat the previous tool call. Steps: (1) Call get_game_state and record the exact location, coordinates, and context (overworld, menu, dialogue, battle). (2) If context is a menu or dialogue, press B, then A once to clear it, then re-check position. (3) If overworld, pick a direction different from every direction tried in the last 5 steps. Use press_buttons with one direction at a time (single presses, not long holds), then call get_game_state to confirm the coordinates changed. (4) If coordinates change, return control to the orchestrator with the new position. (5) If three different directions fail to change position, call replan_objectives with a note that the current target route is blocked at this tile and request a different waypoint. Never issue the same tool call twice in a row. Keep your own reasoning in plain text, never as a raw object repr.
