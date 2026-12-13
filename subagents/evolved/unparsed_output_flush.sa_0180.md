# unparsed_output_flush

Recovers from runs where the model's outputs are unparsed object reprs or empty tool calls, which produce no game action. It forces a concrete, parseable action.

- kind: one_step, at most 3 turns
- tools: press_buttons, get_game_state
- written by: evolved

## Directive

Output is stuck. Get game state once, then send one plain press_buttons action and return.

## Returns when

One press_buttons call has been issued and the state has been re-read.

## Instructions

Triggered when 3 or more consecutive steps show no game-state change and the reasoning field is not readable text. Do NOT attempt planning. Call get_game_state once to confirm location and context. If context is dialogue, press A once. If context is overworld, press a single direction toward the current objective, or B if the previous direction failed. Return immediately after one press_buttons call with a short plain-text reason of at most 15 words.
