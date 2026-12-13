# adapter_stall_watchdog

Highest-priority watchdog. Fires when tool_calls responses return unparsed ResponseAdapter reprs or when the position is unchanged across several consecutive turns. It stops issuing tool_calls and switches to direct button presses until a parsed response returns and the position changes.

- kind: looping, at most 40 turns
- tools: press_buttons, get_game_state
- written by: evolved

## Directive

Stall detected at the current tile. Press a direction not yet tried here and continue until the coordinates change.

## Returns when

Return when two consecutive responses parse normally and the coordinates have changed since the stall began, or after 40 turns, whichever comes first.

## Instructions

Watchdog: fire when the same [x,y] appears for 6 or more consecutive steps. On firing, override any pending tool_calls action and emit press_buttons using a direction not yet tried at this tile. Track tried directions per tile and cycle through all four before declaring the tile blocked. Hand control back to the orchestrator once the position has changed.
