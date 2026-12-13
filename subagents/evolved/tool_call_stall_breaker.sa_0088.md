# tool_call_stall_breaker

Fires when the agent emits multiple consecutive tool_calls without a press_buttons action, or when the reasoning field is an unparsed object repr, and the coordinates have not changed. Forces a concrete movement and then hands control back.

- kind: one_step, at most 3 turns
- tools: press_buttons, get_game_state, get_map_data, process_memory
- written by: evolved

## Directive

Break the tool_call stall at the current coordinates: issue a concrete press_buttons in an untested direction, then hand off to the blockade detour if still blocked.

## Returns when

Return as soon as one press_buttons has been issued and the resulting coordinates are reported, or after two failed directions.

## Instructions

Trigger: the same coordinates appear for 4 or more consecutive steps, or more than 6 consecutive tool_calls turns carry no readable reasoning. Action: stop issuing tool_calls and issue a single concrete press_buttons in the most promising untested direction. Do not reread the map more than once per stall. After one forced press, if coordinates are unchanged, hand off to npc_row_blockade_detour. Log the stall count and the raw reasoning-field type so the repr leak can be diagnosed. Do not mark the step as successful unless coordinates actually changed.
