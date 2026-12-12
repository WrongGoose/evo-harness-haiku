# tool_call_deadlock_forcer

Breaks a tool_calls deadlock where the agent repeatedly emits tool_calls that produce no state change (same coords, unparsed ResponseAdapter output). Forces a plain, directly-parsed button action to re-sync the game and the response channel.

- kind: one_step, at most 3 turns
- tools: get_game_state, press_buttons, process_trajectory_history
- written by: evolved

## Directive

Deadlock detected at the current coordinate (stalled tool_calls). Break the deadlock with press_buttons only. Rotate through unblocked directions, record blocked ones, and report the first coordinate change.

## Returns when

Return when coordinates have changed from the stalled position, or after 3 button presses have failed to change them. Include the final coordinates and screen state in the return message.

## Instructions

Activate when the same coordinate appears in 5 or more consecutive steps with tool_calls actions and no coordinate change. Do not retry tool_calls. Choose the next move by rotating through directions not yet blocked at this coordinate (order: the direction toward the stated goal first, then perpendicular directions, then the reverse). Use press_buttons only. If a direction produces no movement twice, mark it blocked for this coordinate and rotate. Never press a direction already marked blocked at this coordinate unless the stall has lasted over 20 steps, in which case try the blocked directions once more. Return once the position has changed by at least 2 tiles.
