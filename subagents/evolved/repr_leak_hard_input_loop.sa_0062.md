# repr_leak_hard_input_loop

Looping recovery for when the reasoning channel repeatedly returns a Python object repr (e.g. 'ResponseAdapter object at 0x...') instead of text. Issues concrete press_buttons inputs every turn, ignores the corrupted reasoning, and tracks coordinates to confirm the player is moving.

- kind: looping, at most 40 turns
- tools: press_buttons, get_game_state, get_map_data
- written by: evolved

## Directive

Escape a stuck coordinate: choose an untried direction each turn, record failures, and do not repeat blocked pairs.

## Returns when

Normal plain-text reasoning returns for 3 consecutive turns, or the player's coordinates change by at least 3 tiles from the start position, or max_turns is reached.

## Instructions

Triggered after a repr leak persists for more than 5 consecutive turns at the same coordinate. Issue a concrete movement sequence, alternating between a press toward an unexplored or open neighbor and a press back. Track each (coordinate, direction) pair tried, and treat any pair that failed twice as blocked. Do not return control to the orchestrator until the coordinate changes or 12 turns have passed. Do not spend turns on the ledge at (37,13) or any other cell already marked as one-way blocked from this direction.
