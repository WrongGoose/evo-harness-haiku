# repr_leak_hard_input_loop

Looping recovery for when the reasoning channel repeatedly returns a Python object repr (e.g. 'ResponseAdapter object at 0x...') instead of text. Issues concrete press_buttons inputs every turn, ignores the corrupted reasoning, and tracks coordinates to confirm the player is moving.

- kind: looping, at most 40 turns
- tools: press_buttons, get_game_state, get_map_data
- written by: evolved

## Directive

Under repr leak, send a press_buttons every turn with alternating walkable directions until movement resumes.

## Returns when

Normal plain-text reasoning returns for 3 consecutive turns, or the player's coordinates change by at least 3 tiles from the start position, or max_turns is reached.

## Instructions

Enforce forced input under repr leak. When the response is an adapter repr with no action, treat it as a failed turn and send press_buttons on the next turn. Alternate between two directions that are both walkable per the last map read. Escalate to low_hp_no_progress_breaker if HP is low, since a stall at low HP risks a lost battle.
