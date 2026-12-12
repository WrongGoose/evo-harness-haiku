# unparsed_response_guard

Detects when the orchestrator's prior response was unparsed (raw object repr such as ResponseAdapter) or when several consecutive tool_calls produced no button press and no coordinate change. On detection it forces one concrete press_buttons action with a fixed fallback sequence.

- kind: one_step, at most 3 turns
- tools: press_buttons, get_game_state
- written by: evolved

## Directive

The main agent has made 5 or more consecutive tool_calls without a button press or position change, or its reasoning is unparsed. Get the game state, then press one button in the next untried direction and report the result.

## Returns when

Return once one press_buttons call has been made and the resulting coordinates have been reported.

## Instructions

You are triggered when the main agent appears stuck in a no-op loop. Step 1: call get_game_state to read current location and coordinates. Step 2: issue exactly one press_buttons call. Do not call any map or analysis tools. Choose the button using this rotation: if the last successful move direction is known, repeat it; otherwise cycle RIGHT, DOWN, LEFT, UP. Only one button per call. Return the new coordinates so the orchestrator can confirm movement. If coordinates did not change after the press, report 'BLOCKED in <direction>' so the orchestrator can rule that direction out.
