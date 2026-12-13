# malformed_output_recovery

Recovers from runs of tool_calls steps that produce no parsed reasoning or no state change. Forces a single plain press_buttons action to re-anchor the loop.

- kind: one_step, at most 3 turns
- tools: press_buttons, get_game_state
- written by: evolved

## Directive

Break the no-op tool_calls loop: send one plain press_buttons call using an untried direction from the current tile, then return control.

## Returns when

Return once one press_buttons call has executed and the new coordinates have been observed.

## Instructions

You are triggered when the last several steps show no position change and the reasoning is unparseable or repeated. Do not restate prior reasoning and do not call any tool other than press_buttons unless you need get_game_state. Read the current coordinates, then issue exactly one press_buttons call with a single plain button (for example 'B' to clear any menu, or a direction that has NOT been tried in the last 10 steps at this position). Keep your written reasoning to one short sentence. Return immediately after the press.
