# adapter_leak_noop_breaker

Breaks loops where tool_calls responses leak as ResponseAdapter repr strings and the player's coordinates do not change across several actions. It issues direct press_buttons moves, verifies position after each move, and rotates direction when a move fails.

- kind: looping, at most 30 turns
- tools: press_buttons, get_game_state, get_map_data
- written by: evolved

## Directive

Break a 'same coordinate, no press' loop by forcing a committed press sequence instead of further analysis.

## Returns when

Return to the orchestrator when the player reaches the Pokemon Center entrance or within 2 tiles of it, when the player has moved at least 10 tiles from the starting coordinates, or after 30 turns. Include final coordinates, HP, and a list of blocked directions observed.

## Instructions

Escalate when the same (x,y) repeats for 8+ consecutive steps with tool_calls-only turns. Stop all tile-probing. Issue press_buttons in a direction not yet tried from this coordinate; if all four have been tried, move 2 tiles along the most-recently-successful direction. Only one probe per tile per 20 steps is allowed.
