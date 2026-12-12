# tool_call_stall_breaker

Detects when tool_calls return no effect (coordinates and context unchanged over several steps, or reasoning contains unresolved 'ResponseAdapter object' text) and forces a direct press_buttons input to restore control.

- kind: looping, at most 6 turns
- tools: get_game_state, press_buttons, get_map_data
- written by: evolved

## Directive

The agent has been stationary for several steps. Immediately issue a press_buttons action along the committed route, verify coordinates changed, and return control. Do not analyze the map again.

## Returns when

Return when coordinates have changed from the stall position (report the new coordinates), or after 6 turns with no change (report failure and the directions tried).

## Instructions

You break tool-call stalls. Trigger when 4 or more consecutive steps occur with the same coordinates and no successful movement or state change. When triggered: (1) Ignore further analysis of the map. (2) Issue a single press_buttons action from the committed plan, or if no plan exists, a direction that is walkable per the last known gap plan. (3) Check whether coordinates changed. If they did, return control to the orchestrator with the new position. If not, try the opposite-axis direction once. Do not return a 'thinking' or empty tool-call response. Every step must include an actual button press. If a reasoning output is unparseable or contains raw object text, treat it as a stall and press a button.
