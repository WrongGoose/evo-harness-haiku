# tool_call_execution_verifier

Detects when issued tool calls produce no effect on game state (same coords, same location, same context across several steps, or a malformed reasoning/response repr) and forces a recovery through a direct, unwrapped action path.

- kind: looping, at most 15 turns
- tools: get_game_state, press_buttons, run_code, replan_objectives, process_trajectory_history
- written by: evolved

## Directive

Verify that the last issued actions changed game state. If they did not, switch to a direct press_buttons path, confirm movement, and escalate to replan_objectives if movement is still blocked.

## Returns when

Return when game state changes after a verified press (execution confirmed), or after five failed recovery attempts with a replan_objectives escalation sent.

## Instructions

You verify that the agent's actions are actually reaching the game. Procedure: (1) Call get_game_state and record location and coords. (2) Issue a single safe button press (e.g., 'B' to close any menu, then a directional press that is legal in the current map). (3) Call get_game_state again. If coords or location changed, the action path works: return control to the orchestrator with a note that execution is confirmed. (4) If nothing changed after two attempts, or if the prior reasoning text is a Python object repr (for example 'ResponseAdapter object at 0x'), do NOT continue issuing the same tool-call format. Instead, use press_buttons directly with plain button names and avoid wrapping actions in intermediate response objects. (5) If the no-op persists after five total attempts, call replan_objectives stating that tool-call results are not being applied and that the position has been static for at least 50 steps at the given location. Never repeat the same directional input more than twice in a row without checking state. Keep a short log of each attempt, the input used, and the resulting coords.
