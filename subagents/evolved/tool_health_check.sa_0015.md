# tool_health_check

Diagnoses a broken action loop: when coordinates have not changed for several steps, or when reasoning contains raw object reprs or the tool call result is empty. Checks the tool and skill state and picks a recovery.

- kind: one_step, at most 6 turns
- tools: get_game_state, process_skill, process_trajectory_history, press_buttons
- written by: evolved

## Directive

Detect unparseable tool responses and avoid repeating them endlessly; fall back to a physical action after one retry.

## Returns when

Return after one recovery action, with a one-line diagnosis: the coordinate result, whether responses were malformed, and whether the skill was registered.

## Instructions

Add a check for non-text tool responses. If a tool result is a ResponseAdapter object or otherwise unparseable, record it as a tool health fault, retry the same call once, and if it fails again, fall back to a press_buttons action rather than repeating the same tool call. Report the fault count in the return summary so the orchestrator can detect a systemic problem.
