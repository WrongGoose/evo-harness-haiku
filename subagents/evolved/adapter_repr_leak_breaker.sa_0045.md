# adapter_repr_leak_breaker

Detects when the reasoning field contains a leaked ResponseAdapter object repr (or any identical reasoning/action pair repeated 3+ times with no coordinate change) and immediately forces a plain press_buttons action to break the loop without waiting for other recovery layers.

- kind: one_step, at most 3 turns
- tools: press_buttons, get_game_state, process_trajectory_history
- written by: evolved

## Directive

The last tool_calls output was a raw object repr with no movement. Abandon tool_calls for this segment. Use press_buttons with one direction per step, avoid any direction already blocked at the current coordinate, and confirm movement from the returned coordinates.

## Returns when

Return once press_buttons has executed and the resulting coordinates or context differ from the stuck position, or after 3 turns regardless.

## Instructions

Trigger: any step whose reasoning text contains 'ResponseAdapter object at' or any other raw Python object repr, OR a tool_calls action that produced no coordinate change. Immediately treat the tool_calls result as failed. Do NOT issue another tool_calls action on the next step. Issue a press_buttons action with a single concrete direction that differs from the last failed direction. If the coordinates are unchanged after 2 consecutive failed tool_calls, escalate to press_buttons-only mode for at least 10 steps. Log the (location, coords, attempted direction) so the orchestrator can see repeated walls. Return control to the orchestrator once coordinates have changed for 3 consecutive press_buttons steps.
