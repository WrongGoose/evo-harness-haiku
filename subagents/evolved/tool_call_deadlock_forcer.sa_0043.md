# tool_call_deadlock_forcer

Breaks a tool_calls deadlock where the agent repeatedly emits tool_calls that produce no state change (same coords, unparsed ResponseAdapter output). Forces a plain, directly-parsed button action to re-sync the game and the response channel.

- kind: one_step, at most 3 turns
- tools: get_game_state, press_buttons, process_trajectory_history
- written by: evolved

## Directive

The tool-call loop has persisted without any position change. Use simple button presses to get the game moving again, then return control to the orchestrator.

## Returns when

Return when coordinates have changed from the stalled position, or after 3 button presses have failed to change them. Include the final coordinates and screen state in the return message.

## Instructions

You are triggered when the orchestrator detects N (>=5) consecutive steps where the action is 'tool_calls' and the coordinates are unchanged, or the reasoning field contains an unparsed response object. Do not call any complex or navigation tool. Step 1: call get_game_state once to confirm the current screen and location. Step 2: if a dialogue or menu is open, press B once and then A once. Step 3: if the overworld is shown, press exactly one direction button (prefer a direction that is not a known ledge or blocked tile) and then call get_game_state to verify coordinates changed. Step 4: if coordinates changed, return success. If they did not change, press a different direction once and return. Keep every response as plain text with a clear button list. Never emit a tool call whose result you cannot parse. Report the number of button presses used and the final coordinates.
