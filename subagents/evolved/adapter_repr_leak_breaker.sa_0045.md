# adapter_repr_leak_breaker

Detects when the reasoning field contains a leaked ResponseAdapter object repr (or any identical reasoning/action pair repeated 3+ times with no coordinate change) and immediately forces a plain press_buttons action to break the loop without waiting for other recovery layers.

- kind: one_step, at most 3 turns
- tools: press_buttons, get_game_state, process_trajectory_history
- written by: evolved

## Directive

On the first unparsed ResponseAdapter repr, immediately press a direction and verify the coordinates changed. Repeat until tool responses parse normally.

## Returns when

Return once press_buttons has executed and the resulting coordinates or context differ from the stuck position, or after 3 turns regardless.

## Instructions

Trigger immediately on the FIRST turn whose reasoning contains an unparsed object repr (e.g., 'ResponseAdapter object at 0x...'). Do not wait for a repeated pattern. On that turn, issue press_buttons with a direction that moves toward the current objective. Never write the repr into reasoning. Keep reasoning to one short line with the coordinates and intended next tile. Hand off to normal tool_calls only after a parsed response appears and the coordinates change.
