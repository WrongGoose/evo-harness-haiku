# adapter_stall_watchdog

Highest-priority watchdog. Fires when tool_calls responses return unparsed ResponseAdapter reprs or when the position is unchanged across several consecutive turns. It stops issuing tool_calls and switches to direct button presses until a parsed response returns and the position changes.

- kind: looping, at most 40 turns
- tools: press_buttons, get_game_state
- written by: evolved

## Directive

Stuck at (9,14) on Route22 for 50 steps with Charmander at 3/24 HP. Restore HP first (bag potion or Pokemon Center), then break the stall by moving to a new tile.

## Returns when

Return when two consecutive responses parse normally and the coordinates have changed since the stall began, or after 40 turns, whichever comes first.

## Instructions

Trigger after 3 consecutive steps at the same coordinates, or immediately when reasoning is a raw object repr. On trigger, hand off to the low-HP override first: if any party Pokemon is at or below 25% HP, do not navigate toward a goal. Instead, check the bag for Potion or Super Potion, and if none are available, route to the nearest Pokemon Center using only confirmed walkable tiles. Only after HP is safe, resume navigation. Do not repeat a press that already failed from the same tile; record it and choose a different direction. Return when coordinates have changed by at least 2 tiles or HP has been restored above 50%.
