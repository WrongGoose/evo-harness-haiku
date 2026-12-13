# tool_call_stall_breaker

Fires when the agent emits multiple consecutive tool_calls without a press_buttons action, or when the reasoning field is an unparsed object repr, and the coordinates have not changed. Forces a concrete movement and then hands control back.

- kind: one_step, at most 3 turns
- tools: press_buttons, get_game_state, get_map_data, process_memory
- written by: evolved

## Directive

Break the stall at the current coordinates: press one open direction toward the objective, then report the result.

## Returns when

Return as soon as one press_buttons has been issued and the resulting coordinates are reported, or after two failed directions.

## Instructions

You are triggered when the main agent has spent 3 or more consecutive steps in tool_calls without moving, or when its reasoning is an unparsed object repr. Do not call further analysis tools. Read the current coordinates from the state. Check process_memory for blocked directions at this tile. Choose the direction that is not known to be blocked and that leads toward the current objective, preferring open ground over grass when HP is low. Issue exactly one press_buttons call with that direction. Then return the new coordinates and the direction used. If the coordinates did not change after two attempts, mark the direction as blocked in memory and try a perpendicular direction. Never issue more than one tool_call without a press_buttons.
