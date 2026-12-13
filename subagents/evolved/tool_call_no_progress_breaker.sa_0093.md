# tool_call_no_progress_breaker

Watchdog for loops where the agent emits tool_calls (or unreadable repr-leaked reasoning) for many consecutive steps while coordinates and location stay unchanged. It converts the loop into one explicit, short, verifiable press_buttons sequence and checks the result.

- kind: one_step, at most 6 turns
- tools: get_game_state, press_buttons, get_map_data, process_trajectory_history
- written by: evolved

## Directive

Detect coordinate stagnation early (8 steps, not 50) and break it by changing the action class instead of repeating the same input.

## Returns when

Return when coordinates change (report new position) or after 4 press attempts with no movement (report failure and the attempted directions).

## Instructions

Trigger rule: if the same Location and Coords appear for 8 or more consecutive tool-call steps, do not repeat the previous action. Immediately hand off to zero_displacement_loop_breaker, or perform its probe sequence yourself: check Context for an open menu or dialogue and clear it with B, probe the four directions one press at a time, and record which directions produced movement. Do not emit the same press_buttons sequence more than twice in a row. If the reasoning field is an unrendered object repr, treat the step as having no usable intent and proceed directly to the probe sequence.
