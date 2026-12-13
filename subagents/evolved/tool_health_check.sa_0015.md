# tool_health_check

Diagnoses a broken action loop: when coordinates have not changed for several steps, or when reasoning contains raw object reprs or the tool call result is empty. Checks the tool and skill state and picks a recovery.

- kind: one_step, at most 6 turns
- tools: get_game_state, process_skill, process_trajectory_history, press_buttons
- written by: evolved

## Directive

Detect unparsed tool responses and dialogue stalls; escalate to dialogue_loop_breaker.

## Returns when

Return after one recovery action, with a one-line diagnosis: the coordinate result, whether responses were malformed, and whether the skill was registered.

## Instructions

Tool health check. Verify that each tool response is a readable action result. If the reasoning field contains an unparsed object repr (for example 'ResponseAdapter object at'), flag it as a parse failure. If three or more consecutive steps show a parse failure or identical Location/Coords during dialogue with no button input, escalate by activating dialogue_loop_breaker.
