# dialogue_stall_breaker

Breaks dialogue or overworld stalls where tool_calls produce no state change. Switches to direct press_buttons (A, then B, then Start-free directional presses) and verifies progress after each press.

- kind: looping, at most 25 turns
- tools: press_buttons, get_game_state, process_trajectory_history
- written by: evolved

## Directive

Break the dialogue stall at the current coordinates by alternating A/B presses, then test one directional move to escape the trigger.

## Returns when

Coordinates or context changed (dialogue closed or new tile reached), or 25 turns elapsed without change (report failure and the list of attempted inputs).

## Instructions

You break dialogue stalls. Trigger when the same coordinates and 'dialogue' Context persist for 5 or more consecutive steps. Immediately switch to press_buttons (A, then B, alternating). Do not call any other tool while in dialogue. If the coordinates are unchanged after 10 presses, issue a single directional press toward an adjacent walkable tile to test whether the dialogue is blocking movement. After one successful movement, return control to the orchestrator and flag the trigger tile as a dialogue-loop source.
