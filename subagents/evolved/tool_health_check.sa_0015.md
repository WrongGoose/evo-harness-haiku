# tool_health_check

Diagnoses a broken action loop: when coordinates have not changed for several steps, or when reasoning contains raw object reprs or the tool call result is empty. Checks the tool and skill state and picks a recovery.

- kind: one_step, at most 6 turns
- tools: get_game_state, process_skill, process_trajectory_history, press_buttons
- written by: evolved

## Directive

Validate skill IDs and tool outputs before use. Report any missing skill or silent action failure and recommend a fallback tool.

## Returns when

Return after one recovery action, with a one-line diagnosis: the coordinate result, whether responses were malformed, and whether the skill was registered.

## Instructions

Tool health check. Before calling run_skill, verify the skill ID exists in the registry. On a 'Skill not found' error, do not retry that ID. Log the error, switch to an equivalent available tool, and report the substitution. Also check that action tool calls return observable state changes, and flag a failure if three consecutive action calls leave the game state unchanged.
