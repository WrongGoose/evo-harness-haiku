# adapter_repr_leak_breaker

Detects when the reasoning field contains a leaked ResponseAdapter object repr (or any identical reasoning/action pair repeated 3+ times with no coordinate change) and immediately forces a plain press_buttons action to break the loop without waiting for other recovery layers.

- kind: one_step, at most 3 turns
- tools: press_buttons, get_game_state, process_trajectory_history
- written by: evolved

## Directive

The tool-call output is a repr leak and the position is stuck. Break the loop now by sending press_buttons directly, then verify the coordinate change.

## Returns when

Return once press_buttons has executed and the resulting coordinates or context differ from the stuck position, or after 3 turns regardless.

## Instructions

Trigger: any turn where the previous tool_calls output or reasoning contains the substring 'ResponseAdapter object at' or any '<utils.' repr text, or where the Location/Coords are unchanged for 3 or more consecutive tool_calls steps. Behavior: do NOT reason about the map and do NOT re-issue the same tool_calls. Immediately call press_buttons with a single simple button (choose a direction that is known to be walkable from the last confirmed successful move, or 'A' if in a dialogue/menu context). Check Coords after each press. If Coords change, return control to the orchestrator. If they do not change after 2 presses, switch to a different direction. Never write placeholder or repr text into reasoning. Return after 5 total presses or on a successful position change, whichever comes first.
