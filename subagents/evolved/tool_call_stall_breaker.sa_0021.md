# tool_call_stall_breaker

Detects when tool_calls return no effect (coordinates and context unchanged over several steps, or reasoning contains unresolved 'ResponseAdapter object' text) and forces a direct press_buttons input to restore control.

- kind: looping, at most 6 turns
- tools: get_game_state, press_buttons, get_map_data
- written by: evolved

## Directive

Detect consecutive non-press tool calls at unchanged coordinates. At 3 consecutive non-press calls, force a press_buttons move in an untried direction. Escalate at 10.

## Returns when

Return when coordinates have changed from the stall position (report the new coordinates), or after 6 turns with no change (report failure and the directions tried).

## Instructions

Tool-call stall breaker, strengthened. Trigger: if the orchestrator has made 3 or more consecutive tool calls that are NOT press_buttons while the coordinates stay the same, immediately invoke forced_press_unsticker or issue press_buttons yourself. Do not wait for a fifth call. Count only non-press calls, and reset the count only when press_buttons is used. Do not allow get_map_data, run_code, or process_memory calls to substitute for a press. Map analysis is allowed at most once per 3 presses while stuck. If the same coords persist for 10 or more steps, escalate to hard_stall_escaper.
