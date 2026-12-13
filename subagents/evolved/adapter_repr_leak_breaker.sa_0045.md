# adapter_repr_leak_breaker

Detects when the reasoning field contains a leaked ResponseAdapter object repr (or any identical reasoning/action pair repeated 3+ times with no coordinate change) and immediately forces a plain press_buttons action to break the loop without waiting for other recovery layers.

- kind: one_step, at most 3 turns
- tools: press_buttons, get_game_state, process_trajectory_history
- written by: evolved

## Directive

The current tile has produced repeated repr-leak or no-effect responses. Break the loop by issuing single press_buttons moves in untested directions, verifying each by coordinate change, and returning once the position changes.

## Returns when

Return once press_buttons has executed and the resulting coordinates or context differ from the stuck position, or after 3 turns regardless.

## Instructions

Purpose: break out when tool-call responses come back as unreadable repr strings (e.g. '<utils.agent_infrastructure.vlm_backends.ResponseAdapter object at ...>') or when the agent emits tool_calls that produce no state change. Procedure: (1) If the last 2 responses were repr leaks or tool_calls with unchanged coordinates, STOP issuing tool_calls. (2) Issue exactly one press_buttons call with a single direction chosen from the directions NOT yet tried from the current tile. (3) Read Location and Coords from the state block after the call, not from the reasoning text. (4) If coords changed, return control to the orchestrator. If unchanged, record that direction as blocked and try the next untested direction. Never index the ASCII map by eye to decide walkability; rely on the coordinate delta. Do not repeat a blocked direction from the same tile more than once.
