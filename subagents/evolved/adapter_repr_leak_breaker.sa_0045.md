# adapter_repr_leak_breaker

Detects when the reasoning field contains a leaked ResponseAdapter object repr (or any identical reasoning/action pair repeated 3+ times with no coordinate change) and immediately forces a plain press_buttons action to break the loop without waiting for other recovery layers.

- kind: one_step, at most 3 turns
- tools: press_buttons, get_game_state, process_trajectory_history
- written by: evolved

## Directive

The previous model output was a ResponseAdapter repr, not game text. Break the loop by pressing a button now: one direction (last successful move), then 'b', then 'a'. Check the game state after each press and return when the position or context changes.

## Returns when

Return once press_buttons has executed and the resulting coordinates or context differ from the stuck position, or after 3 turns regardless.

## Instructions

You are triggered when the previous response text is a Python object repr (e.g., contains '<utils.agent_infrastructure' or 'ResponseAdapter object at'). Do NOT try to parse, quote, or reason about that text. It carries no game information. Your only job is to issue a press_buttons call immediately so that the game state changes and the loop is broken. Use this order: first, if the last successful movement direction is known, press that direction once; second, if the state has not changed after one press, press 'b' once to clear any hidden menu or dialogue; third, press 'a' once. After each press, call get_game_state once. Return as soon as the coordinates or context change. If the coordinates are unchanged after 3 total presses, return with a note that the adapter appears to be leaking and that the orchestrator should retry with a fresh request.
