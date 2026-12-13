# unparsed_response_guard

Detects when the orchestrator's prior response was unparsed (raw object repr such as ResponseAdapter) or when several consecutive tool_calls produced no button press and no coordinate change. On detection it forces one concrete press_buttons action with a fixed fallback sequence.

- kind: one_step, at most 3 turns
- tools: press_buttons, get_game_state
- written by: evolved

## Directive

Recover from adapter repr leak: issue press_buttons only, no tool_calls. Move toward the current objective; verify progress by Coords change each turn.

## Returns when

Return once one press_buttons call has been made and the resulting coordinates have been reported.

## Instructions

Trigger: the reasoning text contains 'ResponseAdapter object at 0x' or the previous 2+ turns had action 'tool_calls' with no state change. On trigger, stop issuing tool_calls entirely. Use press_buttons only, with one direction per call chosen from the current objective or the last known good direction. After each press, check whether Coords changed. If coords changed, continue the same direction for up to 4 presses. If coords did not change after 2 presses in the same direction, switch to a perpendicular direction. Do not write reasoning that quotes or describes the adapter object; state only the coordinate delta. Exit the subagent when the 'tool_calls' pattern has not recurred for 5 consecutive turns.
