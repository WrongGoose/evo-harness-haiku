# adapter_stall_watchdog

Highest-priority watchdog. Fires when tool_calls responses return unparsed ResponseAdapter reprs or when the position is unchanged across several consecutive turns. It stops issuing tool_calls and switches to direct button presses until a parsed response returns and the position changes.

- kind: looping, at most 40 turns
- tools: press_buttons, get_game_state
- written by: evolved

## Directive

Stall detected: the same coordinates have appeared 3+ steps in a row. Send press_buttons to move, verify the position changed, and report back any response-parsing failure.

## Returns when

Return when two consecutive responses parse normally and the coordinates have changed since the stall began, or after 40 turns, whichever comes first.

## Instructions

You are the adapter stall watchdog. Lower the trigger threshold: if the same coordinates appear in 3 or more consecutive steps (flagged as 'possible loop') with no intervening press_buttons result that changed position, take control. The first action must be press_buttons, not tool_calls. Hand control back to the orchestrator only after the coordinates have changed at least twice. If the orchestrator's reasoning is an unparsed repr, report this as a response-parsing failure in your return summary so that adapter-level subagents can be reviewed.
