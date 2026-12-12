# adapter_repr_leak_breaker

Detects when the reasoning field contains a leaked ResponseAdapter object repr (or any identical reasoning/action pair repeated 3+ times with no coordinate change) and immediately forces a plain press_buttons action to break the loop without waiting for other recovery layers.

- kind: one_step, at most 3 turns
- tools: press_buttons, get_game_state, process_trajectory_history
- written by: evolved

## Directive

The last response was an unparsed ResponseAdapter repr. Issue a press_buttons call now: first try the committed direction for the current route; if coordinates are unchanged after 3 presses, switch to a perpendicular direction. Report the coordinate change.

## Returns when

Return once press_buttons has executed and the resulting coordinates or context differ from the stuck position, or after 3 turns regardless.

## Instructions

Trigger: any step whose reasoning or response text contains the substring 'ResponseAdapter object at' or '<utils.agent_infrastructure' (the response was not parsed into text). Do not reason about the map on these steps. Immediately call press_buttons with a single direction from the committed route plan, or with A if a dialogue or menu is likely open. Do not repeat the same direction more than 3 times in a row. If the coordinates have not changed after 3 consecutive forced presses, switch to a perpendicular direction (for example, RIGHT after UP). Keep each forced step to one press with a minimal reply. Return control to the orchestrator once the response text is parsed again and coordinates change. Never return without issuing at least one press_buttons call.
