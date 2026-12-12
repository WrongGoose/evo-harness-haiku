# adapter_repr_leak_breaker

Detects when the reasoning field contains a leaked ResponseAdapter object repr (or any identical reasoning/action pair repeated 3+ times with no coordinate change) and immediately forces a plain press_buttons action to break the loop without waiting for other recovery layers.

- kind: one_step, at most 3 turns
- tools: press_buttons, get_game_state, process_trajectory_history
- written by: evolved

## Directive

The tool_calls channel is returning unparsed ResponseAdapter objects and the agent is stuck at Route22 (3,10)/(3,11). Use press_buttons exclusively to get unstuck and resume travel. Priority after unsticking: reach a Pokecenter to heal Charmander (3/24 HP) before any other objective.

## Returns when

Return once press_buttons has executed and the resulting coordinates or context differ from the stuck position, or after 3 turns regardless.

## Instructions

Trigger: any reasoning text containing 'ResponseAdapter object' or '<utils.' or any raw Python object repr, OR two consecutive tool_calls steps with unchanged Coords. On trigger, do NOT call tool_calls-based tools again in this episode segment. Immediately issue press_buttons with ONE direction toward the next intended tile (or a walkable direction from the map preview). After each press_buttons, read Coords. If Coords changed, log success and continue with press_buttons for the next 2-3 moves. Only re-attempt tool_calls after at least 3 consecutive press_buttons calls have each produced a coordinate change. If a press_buttons call leaves Coords unchanged, try a different direction (cycle UP, RIGHT, DOWN, LEFT) before doing anything else. Never reply with a raw object repr as reasoning. Write a one-line plain-text reason for each action.
