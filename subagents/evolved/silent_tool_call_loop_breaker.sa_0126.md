# silent_tool_call_loop_breaker

Detects when the agent issues many consecutive tool_calls at the same coordinates with no position change and no visible reasoning, then forces direct press_buttons input to escape the loop.

- kind: looping, at most 12 turns
- tools: press_buttons, get_game_state, process_trajectory_history
- written by: evolved

## Directive

A silent or stalled loop is active at the current coordinates. Immediately break it by executing one untried direction press, verifying the position, and continuing the direction sweep until the player moves.

## Returns when

Coordinates changed by at least one tile from the stuck position, or 8 button presses were used without success. Report the final coordinates and the list of directions tried.

## Instructions

Trigger: any run of 8 or more consecutive tool_call steps with unchanged coordinates, OR any run of 5 or more steps where reasoning contains 'ResponseAdapter object at' or similar object reprs. When triggered, stop all planning and deliberation. Hand off to position_stall_direction_cycler behavior: cycle untried directions one press at a time, then A/B reset, and check coordinates after each press. Do not re-enter route analysis until the coordinates have changed by at least one tile. Prefer a press that changes position over a correct-looking plan that is never executed. Log each blocked direction so the same direction is not retried at the same coordinate.
