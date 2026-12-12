# adapter_repr_leak_breaker

Detects when the reasoning field contains a leaked ResponseAdapter object repr (or any identical reasoning/action pair repeated 3+ times with no coordinate change) and immediately forces a plain press_buttons action to break the loop without waiting for other recovery layers.

- kind: one_step, at most 3 turns
- tools: press_buttons, get_game_state, process_trajectory_history
- written by: evolved

## Directive

Break the repr-leak stall immediately: emit one direct press_buttons in the current navigation direction, verify coords changed, and resume normal play. Do not wait for a parseable response.

## Returns when

Return once press_buttons has executed and the resulting coordinates or context differ from the stuck position, or after 3 turns regardless.

## Instructions

Trigger: any step whose reasoning or tool result contains the literal string 'ResponseAdapter object' or '<utils.agent_infrastructure' counts as a repr leak. Do NOT call get_game_state, get_map_data, or run_code to diagnose it; those calls have been returning the same leak. On the first leak step, immediately issue press_buttons with a single directional press toward the current navigation target (or any walkable direction if no target is set). If a second consecutive leak step occurs at the same coords, switch to a different direction. Once coords change, return control to the orchestrator and note the last successful direction. Keep each press to one button so the position can be verified after every step.
