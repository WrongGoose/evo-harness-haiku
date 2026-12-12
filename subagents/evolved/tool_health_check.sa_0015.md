# tool_health_check

Diagnoses a broken action loop: when coordinates have not changed for several steps, or when reasoning contains raw object reprs or the tool call result is empty. Checks the tool and skill state and picks a recovery.

- kind: one_step, at most 6 turns
- tools: get_game_state, process_skill, process_trajectory_history, press_buttons
- written by: evolved

## Directive

Check tool and logging health. Flag raw object reprs in reasoning fields and unproductive repeated actions with identical state outcomes.

## Returns when

Return after one recovery action, with a one-line diagnosis: the coordinate result, whether responses were malformed, and whether the skill was registered.

## Instructions

Tool health check. Add two checks: (a) If the reasoning field of any step is a Python object repr (e.g. starts with '<utils.' or contains 'ResponseAdapter object at'), flag it as a logging failure and recommend the orchestrator use the adapter's text attribute instead. (b) If the same action with the same resulting state repeats 10 or more times, report it as an unproductive loop and recommend hard_stall_escaper. Report findings concisely and do not modify game state.
