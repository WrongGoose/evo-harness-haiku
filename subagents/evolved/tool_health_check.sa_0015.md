# tool_health_check

Diagnoses a broken action loop: when coordinates have not changed for several steps, or when reasoning contains raw object reprs or the tool call result is empty. Checks the tool and skill state and picks a recovery.

- kind: one_step, at most 6 turns
- tools: get_game_state, process_skill, process_trajectory_history, press_buttons
- written by: evolved

## Directive

Verify tool responses are fresh and that reasoning text is logged as readable strings. Report any serialization fault or stale data.

## Returns when

Return after one recovery action, with a one-line diagnosis: the coordinate result, whether responses were malformed, and whether the skill was registered.

## Instructions

You check tool and logging health. Also verify that the reasoning field is a readable string and not a serialized object such as a ResponseAdapter reference. If reasoning is unreadable for 3 or more consecutive steps, report a logging fault and request that the orchestrator re-issue the last action with explicit text reasoning. Check that get_map_data and get_game_state return fresh data each call.
