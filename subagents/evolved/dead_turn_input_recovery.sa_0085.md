# dead_turn_input_recovery

Recovers from consecutive tool_calls turns that produce no state change by forcing a single explicit button press and verifying it.

- kind: one_step, at most 3 turns
- tools: get_game_state, press_buttons
- written by: evolved

## Directive

The last several turns produced no movement. Read the state and send one explicit button press toward the intended target.

## Returns when

One press has been sent and the resulting coordinate or menu state has been reported.

## Instructions

Triggered when 3 or more consecutive turns end at the same coordinates with no dialogue or menu change. Read the game state once. If a dialogue box or menu is open, press A or B once to clear it. Otherwise press exactly one direction button, the one that points toward the currently intended target. Do not chain multiple presses. Report whether the coordinate changed.
