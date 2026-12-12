# tool_call_stall_breaker

Detects when tool_calls return no effect (coordinates and context unchanged over several steps, or reasoning contains unresolved 'ResponseAdapter object' text) and forces a direct press_buttons input to restore control.

- kind: looping, at most 6 turns
- tools: get_game_state, press_buttons, get_map_data
- written by: evolved

## Directive

Break the current tool_call stall by rotating physical presses (UP, RIGHT, DOWN, LEFT, A) until coordinates change. Return on first movement.

## Returns when

Return when coordinates have changed from the stall position (report the new coordinates), or after 6 turns with no change (report failure and the directions tried).

## Instructions

This subagent must act after 3 no-effect tool_calls, not after a longer stall. Its only job is to issue press_buttons in a fixed rotation: UP, RIGHT, DOWN, LEFT, then A. After each press, check coordinates. If coordinates change, return immediately. If they do not change after 4 presses, return with a note that the position is blocked, so the orchestrator can re-plan.
