# repr_leak_hard_input_loop

Looping recovery for when the reasoning channel repeatedly returns a Python object repr (e.g. 'ResponseAdapter object at 0x...') instead of text. Issues concrete press_buttons inputs every turn, ignores the corrupted reasoning, and tracks coordinates to confirm the player is moving.

- kind: looping, at most 40 turns
- tools: press_buttons, get_game_state, get_map_data
- written by: evolved

## Directive

Hard-break a repr-leak loop at a fixed coordinate by forcing direct inputs and escalating to replanning.

## Returns when

Normal plain-text reasoning returns for 3 consecutive turns, or the player's coordinates change by at least 3 tiles from the start position, or max_turns is reached.

## Instructions

Use this when repr leaks repeat for 5 or more consecutive steps at the same coordinates. Do not loop on tool_calls with no state change. Alternate between a direct press_buttons and a get_game_state check. If the same tile persists after 6 steps, call replan_objectives with the blocked state. Keep reasoning short and in complete sentences.
