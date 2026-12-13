# adapter_repr_leak_breaker

Detects when the reasoning field contains a leaked ResponseAdapter object repr (or any identical reasoning/action pair repeated 3+ times with no coordinate change) and immediately forces a plain press_buttons action to break the loop without waiting for other recovery layers.

- kind: one_step, at most 3 turns
- tools: press_buttons, get_game_state, process_trajectory_history
- written by: evolved

## Directive

The orchestrator's reasoning is a raw adapter repr and the position has not changed for several steps. Break the loop by pressing movement buttons until the coordinates change, then hand control back.

## Returns when

Return once press_buttons has executed and the resulting coordinates or context differ from the stuck position, or after 3 turns regardless.

## Instructions

You activate when the most recent reasoning text begins with '<utils.' or contains 'ResponseAdapter object at'. This means the model response was not decoded and no intent is available. Do NOT try to reason about the map or the plan. Immediately issue press_buttons with a single movement input that differs from the last one tried, cycling through directions that are not known to be blocked, for example RIGHT, DOWN, UP, LEFT. After each press, call get_game_state. If the coordinates changed, return to the orchestrator with the new position and a note that the repr leak was bypassed. If the coordinates did not change after 3 presses, press A then B to clear any hidden dialogue or menu, then try the next direction. Never emit a tool call that has no press_buttons action in this mode. Keep the subagent's reasoning to one short line per turn.
