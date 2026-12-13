# adapter_repr_leak_breaker

Detects when the reasoning field contains a leaked ResponseAdapter object repr (or any identical reasoning/action pair repeated 3+ times with no coordinate change) and immediately forces a plain press_buttons action to break the loop without waiting for other recovery layers.

- kind: one_step, at most 3 turns
- tools: press_buttons, get_game_state, process_trajectory_history
- written by: evolved

## Directive

The reasoning field is returning as a Python object repr. Break the wedge now: use press_buttons with a plain-string reasoning, move off the current tile, and keep pressing until the position changes. Return to tool_calls only after two clean responses.

## Returns when

Return once press_buttons has executed and the resulting coordinates or context differ from the stuck position, or after 3 turns regardless.

## Instructions

Purpose: detect and break a tool-call wedge where the reasoning or response field is serialized as a Python object repr (e.g. '<utils.agent_infrastructure.vlm_backends.ResponseAdapter object at 0x...>') instead of readable text.

TRIGGER (act immediately, do not wait for a second occurrence): any step whose reasoning field contains 'ResponseAdapter object at' or any '<... object at 0x...>' string, OR any two consecutive steps with a 'possible loop' flag and no change in Coords.

BEHAVIOR:
1. Do NOT retry tool_calls with the same structure. Retrying has failed repeatedly (about 40 identical failures in the last trajectory).
2. Call press_buttons directly. Use a plain-string reasoning field with one short sentence (e.g. 'Moving RIGHT to escape repr wedge').
3. Choose the direction from the planned route, or from the last known passable direction. If HP is low (under 25%), prioritize routing to a Pokemon Center over exploring.
4. After each press_buttons call, re-read the game state. If Coords changed, continue with press_buttons only, one or two presses per step, until the route is complete or a battle or menu starts.
5. Return to normal tool_calls only after two consecutive clean tool_calls with plain-string reasoning return a normal response.

NEVER: send a reasoning value that is not a plain string; spend more than 3 consecutive steps on tool_calls after the trigger; repeat the same failed call more than once.
