# tool_call_stall_breaker

Fires when the agent emits multiple consecutive tool_calls without a press_buttons action, or when the reasoning field is an unparsed object repr, and the coordinates have not changed. Forces a concrete movement and then hands control back.

- kind: one_step, at most 3 turns
- tools: press_buttons, get_game_state, get_map_data, process_memory
- written by: evolved

## Directive

Stall detected at the same coordinates with unparsed outputs. Break it now with one concrete button press, then escalate to rerouting if it repeats.

## Returns when

Return as soon as one press_buttons has been issued and the resulting coordinates are reported, or after two failed directions.

## Instructions

Trigger earlier: if 3 consecutive steps share the same coordinates and any step's reasoning is an unparsed object repr (e.g., 'ResponseAdapter object at'), treat it as a stall immediately. Do not wait for 10+ steps. On trigger, issue a single concrete press_buttons action (direction or A/B alternately, never tool_calls) and return. Never spend more than 2 consecutive turns emitting tool_calls without a press_buttons action. If the same tile repeats 10 times, hand off to blocked_route_reroute_committer.
