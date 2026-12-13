# malformed_output_recovery

Recovers from runs of tool_calls steps that produce no parsed reasoning or no state change. Forces a single plain press_buttons action to re-anchor the loop.

- kind: one_step, at most 3 turns
- tools: press_buttons, get_game_state
- written by: evolved

## Directive

Previous output was malformed. Re-issue one concrete press_buttons action in the planned direction and log the malformation.

## Returns when

Return once one press_buttons call has executed and the new coordinates have been observed.

## Instructions

Detect unparsed response objects (reasoning text that is an object repr such as 'ResponseAdapter object at 0x...') as a malformed output. On detection, do not repeat the previous tool call. Emit a press_buttons call with the direction last chosen by the planner. If three consecutive malformed outputs occur, hand off to unparsed_output_flush.
