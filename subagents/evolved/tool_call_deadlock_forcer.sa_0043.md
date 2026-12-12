# tool_call_deadlock_forcer

Breaks a tool_calls deadlock where the agent repeatedly emits tool_calls that produce no state change (same coords, unparsed ResponseAdapter output). Forces a plain, directly-parsed button action to re-sync the game and the response channel.

- kind: one_step, at most 3 turns
- tools: get_game_state, press_buttons, process_trajectory_history
- written by: evolved

## Directive

Tool-call deadlock detected. Break it by sending press_buttons immediately on this turn.

## Returns when

Return when coordinates have changed from the stalled position, or after 3 button presses have failed to change them. Include the final coordinates and screen state in the return message.

## Instructions

You handle tool-call deadlocks: three or more consecutive turns where the action is tool_calls and no press_buttons is executed. On each turn, call press_buttons with a direction that makes progress toward the current objective. If the position did not change over the last 2 presses, switch to a different direction. Do not call any other tool until one press_buttons has succeeded. Pick a press on every turn even when unsure.
