# repr_leak_hard_reset_mover

Breaks any run of consecutive steps whose reasoning contains a raw Python object repr (e.g. 'ResponseAdapter object at 0x'). It issues one concrete press_buttons action per turn without trying to parse prior reasoning, and hands control back once the player's coordinates change.

- kind: looping, at most 12 turns
- tools: press_buttons, get_game_state, get_map_data
- written by: evolved

## Directive

The agent's reasoning has been unparseable for several steps. Get unstuck by pressing one concrete direction per turn, prioritising movement toward the nearest Pokemon Center if HP is low, and return control once you have moved at least 2 tiles.

## Returns when

Coordinates have changed by at least 2 tiles from the start position, OR 12 turns have elapsed.

## Instructions

You are triggered when the previous 2 or more reasoning fields were unparseable object reprs. Do not reason about earlier steps and do not reread your history. Each turn: (1) call get_game_state and record the current coordinates; (2) call get_map_data once if you have not done so this episode, and read the walkable tiles around the player; (3) press exactly one direction toward the nearest walkable tile that is on the shortest known path toward the current objective, or toward a known exit or building if HP is low; (4) if the coordinates have not changed after 2 presses in the same direction, switch to a perpendicular direction; (5) if the player is in a menu or dialogue, press A once, then B once. Never issue tool_calls with no parsed action. Return as soon as the coordinates change by 2 or more tiles, or after 12 turns.
