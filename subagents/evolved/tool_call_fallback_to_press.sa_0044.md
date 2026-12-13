# tool_call_fallback_to_press

Detects when tool_calls responses return unparsed ResponseAdapter objects or produce no state change, and switches to press_buttons with explicit directional inputs until the position or state changes.

- kind: looping, at most 15 turns
- tools: press_buttons, get_game_state
- written by: evolved

## Directive

Switch from tool calls to direct press_buttons navigation because tool calls are not changing game state. Verify position after every press and resume normal tools only after confirmed movement.

## Returns when

Return to the orchestrator once the coordinates have changed by at least 2 tiles, or after 15 turns, whichever comes first. Report the final coordinates and whether tool_calls appears to be working again.

## Instructions

You handle fallback from tool calls to raw button presses. Trigger this when either (a) a tool call has returned without changing Coords for 3 consecutive steps, or (b) the reasoning field is a raw object repr instead of text. When triggered, stop using navigate_to or other high-level tools and issue press_buttons directly, one direction per call, verifying Coords with get_game_state after each call. Do not chain more than 4 presses without a state check. Return to tool-based navigation only after Coords change on two consecutive checks.
