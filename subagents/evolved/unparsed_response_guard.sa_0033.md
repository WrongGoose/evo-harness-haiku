# unparsed_response_guard

Detects when the orchestrator's prior response was unparsed (raw object repr such as ResponseAdapter) or when several consecutive tool_calls produced no button press and no coordinate change. On detection it forces one concrete press_buttons action with a fixed fallback sequence.

- kind: one_step, at most 3 turns
- tools: press_buttons, get_game_state
- written by: evolved

## Directive

The response adapter is returning unreadable output and the character is not moving. Break the loop now: send press_buttons in a clear direction, verify the coordinate change, and resume normal navigation only after movement is confirmed.

## Returns when

Return once one press_buttons call has been made and the resulting coordinates have been reported.

## Instructions

Trigger: the last 3 or more consecutive steps show a 'tool_calls' action with reasoning that is not readable text (for example a Python object repr such as '<utils.agent_infrastructure...ResponseAdapter object at ...>'), OR the coordinates are unchanged across 3+ consecutive steps while the action is tool_calls. On trigger, immediately stop issuing tool_calls and issue a plain press_buttons action with one explicit direction (cycle through the directions that are not known to be walls, preferring the direction toward the current route objective). Do not wait for the parse to succeed. After any successful press_buttons that changes coordinates, return control to the orchestrator. If coordinates still do not change after 5 forced presses, escalate to repr_leak_hard_reset_driver (sa_0075). Never emit reasoning that is an object repr; always write a short plain-text sentence describing the intended move.
