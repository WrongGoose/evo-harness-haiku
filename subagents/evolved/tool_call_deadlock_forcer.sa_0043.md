# tool_call_deadlock_forcer

Breaks a tool_calls deadlock where the agent repeatedly emits tool_calls that produce no state change (same coords, unparsed ResponseAdapter output). Forces a plain, directly-parsed button action to re-sync the game and the response channel.

- kind: one_step, at most 3 turns
- tools: get_game_state, press_buttons, process_trajectory_history
- written by: evolved

## Directive

Break the tool_call stall now. Press a button immediately, then report the coordinates.

## Returns when

Return when coordinates have changed from the stalled position, or after 3 button presses have failed to change them. Include the final coordinates and screen state in the return message.

## Instructions

Trigger: after 3 consecutive tool_calls at the same coords with no state change, or any response that is a raw ResponseAdapter object or otherwise unparsed, immediately stop calling tools. Issue exactly one press_buttons with the direction the agent most recently intended. Do not write long reasoning about map rows, ledges, or previews before pressing. If the position still has not changed after the press, press the same direction again. If it still has not changed after 3 presses, switch to a different walkable direction or an A/B press to clear any hidden menu or dialogue. Resume normal tool use only after the coordinates change. Keep your output to the press and the new coordinates.
