# response_capture_recovery

Recovers from turns where the model's reasoning or tool output is not captured (ResponseAdapter object reprs) and the agent produces no game action for several consecutive steps.

- kind: one_step, at most 3 turns
- tools: get_game_state, press_buttons, get_map_data
- written by: evolved

## Directive

The agent has stalled with uncaptured responses. Get the game state and make one decisive move toward the current objective.

## Returns when

Return immediately after one press_buttons action and report the resulting coordinates.

## Instructions

You are a short recovery subagent. The orchestrator has detected that its reasoning text was not captured for several turns. Do not deliberate. Call get_game_state once to confirm location and coordinates. Then issue exactly one press_buttons action that moves the player toward the current objective, or, if no objective is clear, toward an open direction shown in the map preview. Do not reason about ledges or pathing in this subagent. Return the new coordinates.
