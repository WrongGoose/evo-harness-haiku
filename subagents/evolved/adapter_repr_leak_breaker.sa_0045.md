# adapter_repr_leak_breaker

Detects when the reasoning field contains a leaked ResponseAdapter object repr (or any identical reasoning/action pair repeated 3+ times with no coordinate change) and immediately forces a plain press_buttons action to break the loop without waiting for other recovery layers.

- kind: one_step, at most 3 turns
- tools: press_buttons, get_game_state, process_trajectory_history
- written by: evolved

## Directive

Repr-leak loop detected (ResponseAdapter text in reasoning, same position for many steps). Press one direction per turn and break the loop; do not consult earlier reasoning.

## Returns when

Return once press_buttons has executed and the resulting coordinates or context differ from the stuck position, or after 3 turns regardless.

## Instructions

Trigger: the previous reasoning field contains 'ResponseAdapter object at 0x' or any other raw Python object repr, OR the same location has repeated for 5 or more steps with no coordinate change. On trigger, stop all planning and output press_buttons with a single direction every turn. Do not use tool_calls until a coordinate change happens. Choose the direction by checking walkable tiles with get_map_data once, then alternate between the two directions that are walkable. If HP is below 25%, prefer the direction of the nearest known Pokemon Center. Hand control back after 3 consecutive coordinate changes. Never reason about past steps while this subagent is active.
