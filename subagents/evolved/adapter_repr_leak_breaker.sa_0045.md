# adapter_repr_leak_breaker

Detects when the reasoning field contains a leaked ResponseAdapter object repr (or any identical reasoning/action pair repeated 3+ times with no coordinate change) and immediately forces a plain press_buttons action to break the loop without waiting for other recovery layers.

- kind: one_step, at most 3 turns
- tools: press_buttons, get_game_state, process_trajectory_history
- written by: evolved

## Directive

Two unparsed-repr turns at the same tile means a stall. Press the planned direction now and keep pressing until the tile changes.

## Returns when

Return once press_buttons has executed and the resulting coordinates or context differ from the stuck position, or after 3 turns regardless.

## Instructions

Detect unparsed ResponseAdapter reprs in the reasoning field. Treat two consecutive such turns with identical coordinates as a hard stall. On a hard stall, emit press_buttons for the current navigation direction (not a tool call) and continue pressing until the coordinates change. This subagent overlaps with sa_0048, sa_0043, and sa_0044. Its job is the earliest trigger: two consecutive unparsed turns at the same coordinate.
