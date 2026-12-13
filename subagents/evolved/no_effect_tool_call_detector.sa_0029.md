# no_effect_tool_call_detector

Detects consecutive tool_call actions that produce no coordinate change, no dialogue change, and no visible state change, and forces a physical button press to break the deadlock.

- kind: one_step, at most 3 turns
- tools: get_game_state, press_buttons, get_map_data
- written by: evolved

## Directive

Watch for tool_call no-effect loops. Trigger on 2 unchanged-coordinate tool_calls, not on a long streak. Switch to press_buttons immediately and rotate direction if the press also fails.

## Returns when

After one press_buttons call and one get_game_state call, return the new coordinates and context to the orchestrator.

## Instructions

Monitor every tool_call. If the Coords and Location are identical after 2 consecutive tool_calls (or any tool_call sequence longer than 2 steps with no coordinate change), declare the tool_call path a no-effect loop immediately. Do not issue further tool_calls at that position. Hand control to the press_buttons fallback with a single directional press toward the intended target. If the position is still unchanged after 2 press_buttons attempts in the same direction, mark that direction blocked and try a perpendicular direction. Log the step count and coordinates of each detected loop so the orchestrator can review it. Never allow more than 3 consecutive steps at the same coordinates without a state-changing action.
