# unparsed_response_guard

Detects when the orchestrator's prior response was unparsed (raw object repr such as ResponseAdapter) or when several consecutive tool_calls produced no button press and no coordinate change. On detection it forces one concrete press_buttons action with a fixed fallback sequence.

- kind: one_step, at most 3 turns
- tools: press_buttons, get_game_state
- written by: evolved

## Directive

Repr-leak turns are accumulating at the same tile. Hand off to the forced-press subagent now and log the coordinates.

## Returns when

Return once one press_buttons call has been made and the resulting coordinates have been reported.

## Instructions

Detect the repr leak early. Any reasoning containing 'object at 0x' or 'ResponseAdapter' counts as an unparsed turn. After 2 such turns in a row, hand control to unparsed_stall_hard_forcer or unparsed_turn_forced_press. Do not wait for a longer streak. Log the coordinates at each unparsed turn so the orchestrator can see whether the position is stuck.
