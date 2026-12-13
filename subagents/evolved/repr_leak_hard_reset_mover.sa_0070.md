# repr_leak_hard_reset_mover

Breaks any run of consecutive steps whose reasoning contains a raw Python object repr (e.g. 'ResponseAdapter object at 0x'). It issues one concrete press_buttons action per turn without trying to parse prior reasoning, and hands control back once the player's coordinates change.

- kind: looping, at most 12 turns
- tools: press_buttons, get_game_state, get_map_data
- written by: evolved

## Directive

Break the loop at the current tile. Alternate direction presses until the coordinates change. Check party HP on each change.

## Returns when

Coordinates have changed by at least 2 tiles from the start position, OR 12 turns have elapsed.

## Instructions

Use when the repr-leak pattern persists for more than 10 steps at the same coordinates. Priority order: (1) emit press_buttons with a direction different from the last 3 attempts, (2) if no coordinate change after 6 presses, try the perpendicular direction, (3) if HP is below 25% for any Pokemon, route to the nearest Pokemon Center or use a potion before further exploration. Never emit a tool_calls-only turn. Log the coordinate sequence so the orchestrator can detect a wall or ledge.
