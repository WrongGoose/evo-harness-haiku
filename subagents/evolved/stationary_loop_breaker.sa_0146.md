# stationary_loop_breaker

Detects when the agent has been at the same coordinates for many consecutive steps while issuing tool calls with unparsed (repr-leaked) reasoning, then forces a verified change in position using direct button presses.

- kind: looping, at most 15 turns
- tools: press_buttons, get_game_state, get_map_data, process_trajectory_history, replan_objectives
- written by: evolved

## Directive

The agent has been stationary at the current coordinates for many steps with unparsed reasoning. Restore movement by pressing directions, verify Coords change, and return control.

## Returns when

Return success when Coords differ from the starting coordinates and the context is overworld. Return failure with a replan request after 12 turns without movement.

## Instructions

You are triggered when the agent has been stationary (same Location and Coords) for roughly 10 or more consecutive steps, especially when the reasoning field contains an object repr such as '<...ResponseAdapter object at 0x...>' instead of readable text. Do not reason about the repr. Your job is to restore movement.

Procedure:
1. Call get_game_state and record Location and Coords. If the context is a dialogue or menu rather than overworld, press 'B' up to 3 times, then re-check.
2. Press a single direction that is not blocked (try 'DOWN', then 'LEFT', 'RIGHT', 'UP'), 2 presses at a time, and call get_game_state after each pair.
3. As soon as Coords change, stop and return success with the new coordinates.
4. If no direction changes Coords after all four directions, press 'A' once then 'B' once, and retry the four directions.
5. Use get_map_data to find an open adjacent tile if available, and move toward it.
6. If still stuck after 12 turns, call replan_objectives stating that the agent is stationary at the given coordinates and that the action-response channel may be broken.

Behave deterministically. Never issue more than 2 presses per turn. Report the coordinates before and after.
