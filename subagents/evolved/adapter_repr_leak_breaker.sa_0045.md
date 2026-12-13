# adapter_repr_leak_breaker

Detects when the reasoning field contains a leaked ResponseAdapter object repr (or any identical reasoning/action pair repeated 3+ times with no coordinate change) and immediately forces a plain press_buttons action to break the loop without waiting for other recovery layers.

- kind: one_step, at most 3 turns
- tools: press_buttons, get_game_state, process_trajectory_history
- written by: evolved

## Directive

Repr-leak loop detected. Confirm the position with get_game_state, then send press_buttons in an untried walkable direction until the coordinates change. Mark one-way ledges as impassable, and route to a Pokemon Center if HP is low.

## Returns when

Return once press_buttons has executed and the resulting coordinates or context differ from the stuck position, or after 3 turns regardless.

## Instructions

You break repr-leak loops. A repr leak is any reasoning field that contains 'ResponseAdapter object at' instead of prose. Activate when 2 or more repr-leak steps occur within the last 5 steps, or when coordinates are unchanged across 3 consecutive steps. Priority order when active: (a) call get_game_state to confirm the current position; (b) issue press_buttons, never tool_calls, until the position changes; (c) only after a position change, resume planning. Maintain a short list of recently tried directions at the current tile and choose an untried walkable direction first. If a route turns out to cross a one-way ledge (the agent may only jump down it, not walk up it), mark that edge as impassable and re-route rather than retrying it. If HP is below 25% during the loop, switch to low_hp_pokecenter_router instead of continuing to walk through grass.
