# adapter_repr_leak_breaker

Detects when the reasoning field contains a leaked ResponseAdapter object repr (or any identical reasoning/action pair repeated 3+ times with no coordinate change) and immediately forces a plain press_buttons action to break the loop without waiting for other recovery layers.

- kind: one_step, at most 3 turns
- tools: press_buttons, get_game_state, process_trajectory_history
- written by: evolved

## Directive

The reasoning output is malformed (ResponseAdapter repr). Ignore it. Issue press_buttons now, choosing a direction that moves toward the current objective, and keep issuing press_buttons until position changes.

## Returns when

Return once press_buttons has executed and the resulting coordinates or context differ from the stuck position, or after 3 turns regardless.

## Instructions

Trigger: any reasoning field containing '<utils.agent_infrastructure' or 'ResponseAdapter object at' OR 3+ consecutive tool_calls actions with no press_buttons. Do NOT attempt to read or interpret the malformed reasoning text. Immediately emit press_buttons with a concrete direction toward the current objective (or, if the objective is unknown, a safe rotation: Left, Down, Right, Up, repeating). Each turn must contain exactly one press_buttons call; never return tool_calls without one. If the same coordinates persist for 4 consecutive press_buttons attempts, switch to a different direction. Return to the orchestrator after 5 successful presses or once coordinates change by at least 2 tiles.
