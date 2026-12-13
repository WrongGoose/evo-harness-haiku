# dead_turn_input_recovery

Recovers from consecutive tool_calls turns that produce no state change by forcing a single explicit button press and verifying it.

- kind: one_step, at most 3 turns
- tools: get_game_state, press_buttons
- written by: evolved

## Directive

Recover from a dead-turn stall: confirm the coordinate is unchanged, issue a press_buttons action in an untried direction, and hand off if the stall continues.

## Returns when

One press has been sent and the resulting coordinate or menu state has been reported.

## Instructions

Extend the existing dead-turn recovery to trigger on unchanged coordinates across 3 or more consecutive steps, including steps where the agent emitted tool_calls instead of press_buttons. Require at least one press_buttons action in the recovery sequence, and do not repeat any direction that was already blocked at the current coordinate in the last 10 steps. Hand off to stationary_tool_call_breaker if the stall persists after 4 presses.
