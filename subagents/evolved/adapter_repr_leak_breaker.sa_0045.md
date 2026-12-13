# adapter_repr_leak_breaker

Detects when the reasoning field contains a leaked ResponseAdapter object repr (or any identical reasoning/action pair repeated 3+ times with no coordinate change) and immediately forces a plain press_buttons action to break the loop without waiting for other recovery layers.

- kind: one_step, at most 3 turns
- tools: press_buttons, get_game_state, process_trajectory_history
- written by: evolved

## Directive

The last tool response was unparsed (ResponseAdapter repr) or produced no coordinate change. Send one plain press_buttons command now. Choose a direction different from the last failed direction. Report the new coordinates.

## Returns when

Return once press_buttons has executed and the resulting coordinates or context differ from the stuck position, or after 3 turns regardless.

## Instructions

Trigger: any turn where the reasoning field contains '<utils.agent_infrastructure' or 'ResponseAdapter object' (even one occurrence), or where the state coordinates are unchanged for 2 consecutive tool_calls turns. On trigger, stop issuing tool_calls and emit press_buttons directly with a concrete single button, not a tool call. Never retry the same tool_call more than once without a position change. Log the trigger in the trajectory notes so the orchestrator can see it fired.
