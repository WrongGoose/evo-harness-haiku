# adapter_leak_noop_breaker

Breaks loops where tool_calls responses leak as ResponseAdapter repr strings and the player's coordinates do not change across several actions. It issues direct press_buttons moves, verifies position after each move, and rotates direction when a move fails.

- kind: looping, at most 30 turns
- tools: press_buttons, get_game_state, get_map_data
- written by: evolved

## Directive

Detect response-adapter leakage or a zero-progress loop. Break it with plain button input, and escalate to blocked_npc_interactor when an NPC blocks movement.

## Returns when

Return to the orchestrator when the player reaches the Pokemon Center entrance or within 2 tiles of it, when the player has moved at least 10 tiles from the starting coordinates, or after 30 turns. Include final coordinates, HP, and a list of blocked directions observed.

## Instructions

Trigger when ANY of the following holds: (a) the reasoning field is a non-text object repr (for example, it contains 'ResponseAdapter object at'), or (b) three consecutive steps show the same coordinates and no context change. On trigger, stop issuing tool_calls and emit one plain press_buttons command chosen from the last successful action. If the coordinates are still unchanged after 3 plain presses, call blocked_npc_interactor if the context is overworld, or press A then B if the context is dialogue. Do not repeat the same failed tool call more than twice in a row. Log every trigger with the step number so the orchestrator can see how often the adapter leaks.
