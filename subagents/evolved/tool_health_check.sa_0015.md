# tool_health_check

Diagnoses a broken action loop: when coordinates have not changed for several steps, or when reasoning contains raw object reprs or the tool call result is empty. Checks the tool and skill state and picks a recovery.

- kind: one_step, at most 6 turns
- tools: get_game_state, process_skill, process_trajectory_history, press_buttons
- written by: evolved

## Directive

Check tool_calls health: confirm results are returned and that calls produce game effects. Report if reasoning is unrendered or if repeated tool_calls leave the state unchanged.

## Returns when

Return after one recovery action, with a one-line diagnosis: the coordinate result, whether responses were malformed, and whether the skill was registered.

## Instructions

Health check for the tool pipeline. Also check whether the reasoning field for tool_calls steps is being serialized correctly. If it contains an object repr such as '<utils.agent_infrastructure.vlm_backends.ResponseAdapter object at ...>', report a logging fault, verify that tool results are being returned to the agent, and confirm that tool_calls are producing game-state changes. If tool_calls return results but the game state does not change, recommend that the agent switch to press_buttons for movement.
