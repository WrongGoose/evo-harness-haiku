# tool_call_stall_breaker

Detects when tool_calls return no effect (coordinates and context unchanged over several steps, or reasoning contains unresolved 'ResponseAdapter object' text) and forces a direct press_buttons input to restore control.

- kind: looping, at most 6 turns
- tools: get_game_state, press_buttons, get_map_data
- written by: evolved

## Directive

Break tool-call stalls: when Coords are frozen for 5+ steps, switch to press_buttons in an untried direction and escalate to replan_objectives after 10 steps.

## Returns when

Return when coordinates have changed from the stall position (report the new coordinates), or after 6 turns with no change (report failure and the directions tried).

## Instructions

Trigger when Coords are unchanged across 5 or more consecutive steps in overworld context, regardless of the reasoning text. Do not accept repeated plan restatements as progress. The breaker must issue a press_buttons in a direction not yet tried from this tile, then verify Coords. If the stall persists for 10 steps, call replan_objectives with the goal and the list of blocked tiles.
