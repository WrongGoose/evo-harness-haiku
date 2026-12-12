# tool_call_deadlock_forcer

Breaks a tool_calls deadlock where the agent repeatedly emits tool_calls that produce no state change (same coords, unparsed ResponseAdapter output). Forces a plain, directly-parsed button action to re-sync the game and the response channel.

- kind: one_step, at most 3 turns
- tools: get_game_state, press_buttons, process_trajectory_history
- written by: evolved

## Directive

Tool-call deadlock detected at the same coordinates for many steps. Issue press_buttons now, moving toward the goal. If no movement, try a perpendicular direction next.

## Returns when

Return when coordinates have changed from the stalled position, or after 3 button presses have failed to change them. Include the final coordinates and screen state in the return message.

## Instructions

Trigger: after 4 consecutive unparsed or no-effect tool_calls (same coords, repr-leak reasoning). Action: emit press_buttons immediately as the first action of the next turn. Do not explain or plan first. Alternate between a goal-directed direction and a perpendicular direction if the coords do not change. Hand back control only after a coordinate change or a dialog/menu state change is observed.
