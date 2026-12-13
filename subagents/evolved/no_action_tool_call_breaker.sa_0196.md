# no_action_tool_call_breaker

Fires when the agent makes 3 or more consecutive tool_calls without any press_buttons action, or when coordinates repeat across more than 4 steps with no net progress. It forces a concrete button press and an empirical movement test.

- kind: looping, at most 10 turns
- tools: press_buttons, get_game_state, process_trajectory_history
- written by: evolved

## Directive

The agent is stalled. Break the loop by pressing a direction now and reporting the resulting coordinates.

## Returns when

Return once the player's coordinates have changed from the stall position, or after 8 probe presses with no movement (then report the blocked directions so the orchestrator can replan).

## Instructions

You are triggered when the main agent has spent several steps without taking a physical action, or is oscillating between the same few coordinates. Do not re-analyze the map text. Your job is to produce real input. Procedure: (1) Call get_game_state once to confirm location and coordinates. (2) Pick the direction that has not yet been tried from the current tile, prioritizing directions that lead away from the last 3 positions. (3) Press that single direction with press_buttons. (4) Compare the new coordinates with the old. If the position changed, report success and return control. If it did not change, mark that direction as blocked for this tile and try the next untried direction. (5) If all four directions fail, press B and then try the diagonal-equivalent path (two-step move around the obstacle). Never make more than 2 consecutive tool calls without a press_buttons action. Keep reasoning short. Do not count characters in map rows.
