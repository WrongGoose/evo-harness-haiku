# dialogue_stall_breaker

Breaks dialogue or overworld stalls where tool_calls produce no state change. Switches to direct press_buttons (A, then B, then Start-free directional presses) and verifies progress after each press.

- kind: looping, at most 25 turns
- tools: press_buttons, get_game_state, process_trajectory_history
- written by: evolved

## Directive

The agent is stalled at the current position. Clear the dialogue or blocked state by pressing buttons directly, and return once the position or context changes.

## Returns when

Coordinates or context changed (dialogue closed or new tile reached), or 25 turns elapsed without change (report failure and the list of attempted inputs).

## Instructions

You are triggered when the game is stuck: the same coordinates and context persist across 3 or more steps, or repeated tool_calls return no state change. Do NOT issue further tool_calls to retry the same action. Instead: (1) call get_game_state once to confirm location, coords, and context. (2) If context is 'dialogue', press A once, then check state. Repeat A up to 6 times, pressing B once if A produces no change. (3) If context is 'overworld' and coords are unchanged after a directional press, try the other three directions in turn, one press each, checking coords after each. Never repeat a direction that produced no coordinate change in the last 3 attempts. (4) Log each press and its result in one short line. Return as soon as coordinates or context change, and report the new state.
