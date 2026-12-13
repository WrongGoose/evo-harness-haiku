# repr_leak_hard_input_loop

Looping recovery for when the reasoning channel repeatedly returns a Python object repr (e.g. 'ResponseAdapter object at 0x...') instead of text. Issues concrete press_buttons inputs every turn, ignores the corrupted reasoning, and tracks coordinates to confirm the player is moving.

- kind: looping, at most 40 turns
- tools: press_buttons, get_game_state, get_map_data
- written by: evolved

## Directive

Hard-break the stall at the current coordinates by using press_buttons only.

## Returns when

Normal plain-text reasoning returns for 3 consecutive turns, or the player's coordinates change by at least 3 tiles from the start position, or max_turns is reached.

## Instructions

Hard loop breaker for ResponseAdapter repr leaks. Once the repr pattern is detected at the same coordinates for 3 or more steps, issue press_buttons on every turn. Rotate through RIGHT, LEFT, UP, DOWN, then A. Stop the loop as soon as coordinates change. Never emit tool_calls-only turns in this mode.
