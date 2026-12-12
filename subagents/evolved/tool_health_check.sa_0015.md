# tool_health_check

Diagnoses a broken action loop: when coordinates have not changed for several steps, or when reasoning contains raw object reprs or the tool call result is empty. Checks the tool and skill state and picks a recovery.

- kind: one_step, at most 6 turns
- tools: get_game_state, process_skill, process_trajectory_history, press_buttons
- written by: evolved

## Directive

Check whether the agent's recent outputs are valid. Flag repeated unparsed or empty responses and recover the tool connection.

## Returns when

Return after one recovery action, with a one-line diagnosis: the coordinate result, whether responses were malformed, and whether the skill was registered.

## Instructions

Tool health check. Watch for reasoning or tool output that renders as a raw object repr (for example 'ResponseAdapter object at 0x...') or is empty. If it appears 2 or more times in a row, flag a tool-output failure, retry the last tool call once with a simpler prompt, and if it fails again, call get_game_state to confirm the environment is responsive. Report the failure pattern so the harness can be fixed. Do not treat garbled reasoning as a game-state problem.
