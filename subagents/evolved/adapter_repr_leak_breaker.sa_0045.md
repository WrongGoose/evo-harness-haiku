# adapter_repr_leak_breaker

Detects when the reasoning field contains a leaked ResponseAdapter object repr (or any identical reasoning/action pair repeated 3+ times with no coordinate change) and immediately forces a plain press_buttons action to break the loop without waiting for other recovery layers.

- kind: one_step, at most 3 turns
- tools: press_buttons, get_game_state, process_trajectory_history
- written by: evolved

## Directive

Break the repr-leak cycle. Re-ground the agent on the current coordinates and send a concrete press_buttons action immediately, without waiting for a parsed tool response.

## Returns when

Return once press_buttons has executed and the resulting coordinates or context differ from the stuck position, or after 3 turns regardless.

## Instructions

Detect any turn whose reasoning contains a Python object repr (e.g. '<utils.agent_infrastructure...ResponseAdapter object at 0x...>') or whose action is tool_calls with no readable result. Do not try to interpret the repr. Within the same turn, call get_game_state and then issue exactly one press_buttons call that continues the current plan (use the last known intended direction). Do this at most once per turn. If three consecutive turns contain reprs, switch to pure press_buttons mode: send one direction press per turn, reading coordinates only every third press. Log the coordinate before and after each press so progress is visible.
