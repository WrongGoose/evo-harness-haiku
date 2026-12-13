# same_position_stall_breaker

Detects and breaks prolonged no-progress loops where the player coordinates stay identical across many steps in the overworld. It diagnoses the blocker, tries a bounded set of distinct escape actions, and reports the result to the orchestrator.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, process_memory, run_skill, replan_objectives
- written by: evolved

## Directive

Break the same-position stall at the current location by cycling distinct inputs, checking coords after each, and escalating to tool_call_execution_verifier if no movement occurs.

## Returns when

Return success when the player's coordinates change to a new tile and no dialogue or menu is open. Return failure after the bounded attempt sequence with a diagnostic summary (coordinates, attempted directions, visible state, nearby objects).

## Instructions

Trigger when the same coords and location repeat for 8 or more consecutive steps, or when a reasoning field contains a Python object repr instead of text. On trigger, stop repeating the current action. Cycle through a fixed sequence of distinct inputs (for example: B, then a direction perpendicular to the last attempted direction, then A) and check coords after each. If the position is still unchanged after the cycle, call the tool_call_execution_verifier subagent. Do not spend more than 10 consecutive steps on any single recovery attempt. Report the stall count and the inputs tried to the orchestrator.
