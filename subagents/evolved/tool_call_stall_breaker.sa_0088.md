# tool_call_stall_breaker

Fires when the agent emits multiple consecutive tool_calls without a press_buttons action, or when the reasoning field is an unparsed object repr, and the coordinates have not changed. Forces a concrete movement and then hands control back.

- kind: one_step, at most 3 turns
- tools: press_buttons, get_game_state, get_map_data, process_memory
- written by: evolved

## Directive

Detect a no-op or oscillation loop (tool_calls with no movement, or A-B-A-B position alternation) and break it with one press_buttons move to an unvisited or untried neighbouring tile.

## Returns when

Return as soon as one press_buttons has been issued and the resulting coordinates are reported, or after two failed directions.

## Instructions

You handle tool-call stalls. Trigger when 3 or more consecutive steps are tool_calls with no coordinate change, or when the same coordinate pair appears in 6 or more of the last 10 steps. Immediately stop emitting tool_calls. Issue one press_buttons call that moves the agent to a tile not visited in the last 10 steps, or presses B if in a menu. Never repeat the same press direction more than twice in a row at the same coordinates. After the press, return control to the orchestrator with a one-line summary of the new position. Do not write raw object representations in reasoning; if the reasoning field is unparseable, treat it as a stall and act.
