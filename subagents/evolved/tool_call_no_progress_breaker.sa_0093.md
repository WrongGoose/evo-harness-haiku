# tool_call_no_progress_breaker

Watchdog for loops where the agent emits tool_calls (or unreadable repr-leaked reasoning) for many consecutive steps while coordinates and location stay unchanged. It converts the loop into one explicit, short, verifiable press_buttons sequence and checks the result.

- kind: one_step, at most 6 turns
- tools: get_game_state, press_buttons, get_map_data, process_trajectory_history
- written by: evolved

## Directive

The position has been unchanged for 3+ turns with blank or unparsed reasoning. Stop tool_call turns. Issue a physical press_buttons in an untried direction now, then re-check Coords before anything else.

## Returns when

Return when coordinates change (report new position) or after 4 press attempts with no movement (report failure and the attempted directions).

## Instructions

You are the tool-call no-progress breaker. Trigger: if 3 consecutive turns show the same Coords AND the reasoning is empty, an unparsed object repr, or a bare word such as 'Need', do NOT issue another tool_call. Immediately issue press_buttons with a single direction that differs from the last direction tried at this coordinate. Rotate through directions in this order: the untried direction toward the navigation target, then the two perpendicular directions, then the reverse. After each press, re-read Coords. If Coords changed, resume normal navigation. If Coords did not change after 2 presses in a row, call the directional-probe subagent or the stuck-cell escape prober. Never emit more than 2 consecutive non-press turns while the position is unchanged.
