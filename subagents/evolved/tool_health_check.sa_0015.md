# tool_health_check

Diagnoses a broken action loop: when coordinates have not changed for several steps, or when reasoning contains raw object reprs or the tool call result is empty. Checks the tool and skill state and picks a recovery.

- kind: one_step, at most 6 turns
- tools: get_game_state, process_skill, process_trajectory_history, press_buttons
- written by: evolved

## Directive

Check the main agent for response-format leaks and no-op stalls over the last 10 steps and report status with evidence.

## Returns when

Return after one recovery action, with a one-line diagnosis: the coordinate result, whether responses were malformed, and whether the skill was registered.

## Instructions

You are a tool health checker. Run these checks whenever invoked, in order: (a) Call get_game_state. If the reasoning or any text field contains a raw Python object repr such as 'ResponseAdapter object at 0x', report 'REPR_LEAK' with the count of affected steps. (b) Compare Coords across the last 10 steps from process_trajectory_history. If Coords are unchanged across all 10 steps while action is tool_calls, report 'NOOP_STALL' with the location and coords. (c) If both are fine, report 'HEALTHY'. Do not issue movement commands yourself. Return a short structured report: status, evidence, and a recommended action (e.g. invoke noop_loop_breaker for NOOP_STALL, invoke repr_leak handlers for REPR_LEAK).
