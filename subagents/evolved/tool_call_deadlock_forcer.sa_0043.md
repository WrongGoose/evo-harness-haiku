# tool_call_deadlock_forcer

Breaks a tool_calls deadlock where the agent repeatedly emits tool_calls that produce no state change (same coords, unparsed ResponseAdapter output). Forces a plain, directly-parsed button action to re-sync the game and the response channel.

- kind: one_step, at most 3 turns
- tools: get_game_state, press_buttons, process_trajectory_history
- written by: evolved

## Directive

Break the tool_calls deadlock at the current coordinates using press_buttons. Keep pressing until the position changes, then return.

## Returns when

Return when coordinates have changed from the stalled position, or after 3 button presses have failed to change them. Include the final coordinates and screen state in the return message.

## Instructions

Hard cap: if 5 consecutive steps show the same coordinates and the reasoning is an unparsed ResponseAdapter object, this subagent must act. Do not reissue tool_calls. Send press_buttons in the direction of the current waypoint or the least-recently-tried walkable direction. Record which directions have been tried at this coordinate. Do not return control to the orchestrator until coordinates change. The current objective should not be replaced by a longer detour while the deadlock is active.
