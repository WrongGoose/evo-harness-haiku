# silent_tool_call_breaker

Detects when recent tool_calls produce no state change and forces a direct press_buttons to break the no-op cycle.

- kind: one_step, at most 2 turns
- tools: press_buttons, get_game_state, process_trajectory_history
- written by: evolved

## Directive

Break the no-progress cycle at the current coordinates with one direct movement press in a new direction, then report the result.

## Returns when

Return immediately after one press_buttons, reporting the before and after Location and Coords.

## Instructions

You are invoked when the orchestrator sees 8 or more consecutive steps with the same Location and Coords and only tool_calls actions. Do not repeat the tool calls that failed. Read the current state once, then issue exactly one press_buttons with a movement direction that has not been tried recently at these coordinates. If the location is a building interior, prefer DOWN, which usually leads toward the exit. If the location is outdoors, prefer a direction toward an open tile. Return the new Location and Coords after the press.
