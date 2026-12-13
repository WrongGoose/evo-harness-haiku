# repr_leak_hard_input_loop

Looping recovery for when the reasoning channel repeatedly returns a Python object repr (e.g. 'ResponseAdapter object at 0x...') instead of text. Issues concrete press_buttons inputs every turn, ignores the corrupted reasoning, and tracks coordinates to confirm the player is moving.

- kind: looping, at most 40 turns
- tools: press_buttons, get_game_state, get_map_data
- written by: evolved

## Directive

Hard-break the repr-leak loop: press directly, alternate directions, and return once coordinates change.

## Returns when

Normal plain-text reasoning returns for 3 consecutive turns, or the player's coordinates change by at least 3 tiles from the start position, or max_turns is reached.

## Instructions

Hard loop breaker for repr leaks. Activate when 5 or more consecutive steps show the same Coords with ResponseAdapter or repr text in Reasoning. Do not call tool_calls again until you have issued at least one press_buttons. Alternate directions (UP, RIGHT, DOWN, LEFT) across presses, starting with the direction that moves toward the current objective. After each press, record Coords. When Coords change, the loop is broken and control returns. If 10 presses in total produce no movement, call replan_objectives and report that the navigation layer is unresponsive. Do not guess ledge positions or gate locations while in this mode; act on observed coordinate changes only.
