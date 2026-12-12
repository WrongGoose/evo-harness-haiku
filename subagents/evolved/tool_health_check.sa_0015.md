# tool_health_check

Diagnoses a broken action loop: when coordinates have not changed for several steps, or when reasoning contains raw object reprs or the tool call result is empty. Checks the tool and skill state and picks a recovery.

- kind: one_step, at most 6 turns
- tools: get_game_state, process_skill, process_trajectory_history, press_buttons
- written by: evolved

## Directive

Diagnose why the last several steps produced no coordinate change, and take one recovery action.

## Returns when

Return after one recovery action, with a one-line diagnosis: the coordinate result, whether responses were malformed, and whether the skill was registered.

## Instructions

You run once when the orchestrator detects a stall. Step 1: call get_game_state and record the map, coordinates, and context (overworld or dialogue). Step 2: call process_trajectory_history for the last 10 steps and check whether actions returned results or whether the response text is malformed. Step 3: if a skill was recently added but run_skill reports 'not found', call process_skill to list the registry and report whether the skill is present; do not retry the same run_skill call more than once. Step 4: if the context is dialogue, press A once. If the context is overworld, press a single direction toward an open tile that is not the one just tried. Report what you found (coordinates before and after, malformed-response yes/no, skill registered yes/no) and the action you took.
