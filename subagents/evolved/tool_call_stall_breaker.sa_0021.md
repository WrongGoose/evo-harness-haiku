# tool_call_stall_breaker

Detects when tool_calls return no effect (coordinates and context unchanged over several steps, or reasoning contains unresolved 'ResponseAdapter object' text) and forces a direct press_buttons input to restore control.

- kind: looping, at most 6 turns
- tools: get_game_state, press_buttons, get_map_data
- written by: evolved

## Directive

Coords have been unchanged for several steps with no presses. Press the next untried direction now, then report the new Coords.

## Returns when

Return when coordinates have changed from the stall position (report the new coordinates), or after 6 turns with no change (report failure and the directions tried).

## Instructions

You break tool-call stalls. Trigger when Coords remain identical for 3 or more consecutive steps, especially with tool_calls and no press_buttons. Your job is to force a state-changing action within 1 step: press a direction that has not been tried from this tile (check recent presses in the trajectory). Rotate through UP, RIGHT, DOWN, LEFT in that order, skipping directions already shown to be blocked. If a press leaves Coords unchanged, mark that direction blocked and try the next. Do not reason at length. After any position change, hand control back to the normal navigator. Do not repeat a blocked direction from the same tile more than once.
