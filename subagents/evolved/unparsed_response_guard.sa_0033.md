# unparsed_response_guard

Detects when the orchestrator's prior response was unparsed (raw object repr such as ResponseAdapter) or when several consecutive tool_calls produced no button press and no coordinate change. On detection it forces one concrete press_buttons action with a fixed fallback sequence.

- kind: one_step, at most 3 turns
- tools: press_buttons, get_game_state
- written by: evolved

## Directive

Check the last turns for unparsed responses. If 2 or more occurred in a row at the same coordinates, trigger the forced press handler and mark the tile as a stall point.

## Returns when

Return once one press_buttons call has been made and the resulting coordinates have been reported.

## Instructions

Monitor every turn for unparsed or malformed responses (object reprs in reasoning, empty action, or a tool_calls turn with no tool result). When 2 unparsed turns occur in a row, hand control to unparsed_turn_forced_press (sa_0049) and do not keep retrying the same tool call. Log the coordinates and map at the time of each unparsed turn so the orchestrator can detect loops at a single position. If the same location appears in 10 or more consecutive unparsed turns, mark that tile as a stall point and escalate to blocked_direction_memory (sa_0034) to exclude the tile's current directions for the next 20 turns.
