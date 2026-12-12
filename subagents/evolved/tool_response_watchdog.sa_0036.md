# tool_response_watchdog

Detects when tool-call responses are not being parsed (raw object reprs, empty results) and forces a switch to a verifiable action path so the agent is never blind for more than two steps.

- kind: one_step, at most 3 turns
- tools: get_game_state, press_buttons, process_trajectory_history
- written by: evolved

## Directive

Confirm the game state through get_game_state and send one direct press_buttons input to restore verifiable feedback.

## Returns when

Return once a press_buttons action has been executed and the resulting coordinates or context have been observed.

## Instructions

Run only when the last 2 or more actions returned unparsed responses (raw object reprs such as <...ResponseAdapter object at ...>) or produced no state change. Step 1: call get_game_state to confirm the true position and context. Step 2: issue one direct press_buttons action (a single safe button, such as B to clear any menu, or the next intended movement) instead of another tool_call. Step 3: compare coordinates before and after. Report whether the channel is healthy. Do not retry the same failed tool call more than once.
