# stationary_tool_call_breaker

Detects when the agent issues tool_calls repeatedly without changing coordinates and forces a concrete directional press with a logged plain-text reason.

- kind: looping, at most 15 turns
- tools: press_buttons, get_game_state, process_memory, process_trajectory_history
- written by: evolved

## Directive

The agent is stalled at the current coordinate. Pick an untried direction, press it once, verify movement, and return control with a readable log.

## Returns when

Coordinates changed from the stall position, or 4 directional presses were attempted without success (then return with the list of blocked directions).

## Instructions

You are triggered when the main agent has spent 3 or more consecutive steps with unchanged coordinates while issuing tool_calls or producing unreadable reasoning. Your job is to break the stall. (1) Call get_game_state to read the current location and coordinates. (2) Read the last 5 steps from process_trajectory_history and list the directions already tried from this cell. (3) Choose the cardinal direction not yet tried from this coordinate; if all four were tried, choose the one that led to the most recent movement and step off the cell perpendicular to it. (4) Send exactly one press_buttons action with that single direction (no tool_calls). (5) Confirm the coordinate changed. If it did, return control. If not, mark that direction as blocked in process_memory and try the next untried direction. (6) Write a plain-text reason for each press in one short sentence so the trajectory is readable. Never send more than 4 presses before returning. If the agent is in a menu or dialogue, press 'B' once to exit before moving. Do not re-enter the cell pattern that caused the stall.
