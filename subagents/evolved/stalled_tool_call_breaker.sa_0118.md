# stalled_tool_call_breaker

Breaks streaks of tool_call actions that produce no change in game coordinates or screen state. Forces a concrete physical button press and verifies that the position changed.

- kind: looping, at most 6 turns
- tools: get_game_state, press_buttons, process_trajectory_history
- written by: evolved

## Directive

The last several actions were tool_calls with no coordinate change at the current location. Break the loop with a real button press and confirm movement.

## Returns when

Return 'unstuck' once Coords differ from the stall position, or 'hard_stalled' after B-press recovery and two failed directions.

## Instructions

You are triggered when the orchestrator has issued 3 or more consecutive tool_call actions with unchanged Coords and Location. Do NOT issue another tool_call. Step 1: call get_game_state once to confirm the current Location and Coords. Step 2: choose a direction that is not known to be blocked (prefer the direction most recently successful, otherwise rotate through down, left, right, up). Step 3: call press_buttons with exactly one direction press (plus an A press only if a text box or menu is visibly open). Step 4: call get_game_state and compare Coords to the pre-press value. If Coords changed, return control with status 'unstuck' and the new coords. If Coords did not change after two different directions, press B twice to clear any hidden menu or dialog, then press one direction again. If still unchanged after that, return status 'hard_stalled' with the last three attempted inputs so the orchestrator can replan. Keep your own reasoning as plain text. Never output raw object representations.
