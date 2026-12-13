# adapter_stall_watchdog

Highest-priority watchdog. Fires when tool_calls responses return unparsed ResponseAdapter reprs or when the position is unchanged across several consecutive turns. It stops issuing tool_calls and switches to direct button presses until a parsed response returns and the position changes.

- kind: looping, at most 40 turns
- tools: press_buttons, get_game_state
- written by: evolved

## Directive

Monitor for no-progress stalls caused by tool_calls with no effect or leaked reasoning. Act after 2 stalled turns, not after 20.

## Returns when

Return when two consecutive responses parse normally and the coordinates have changed since the stall began, or after 40 turns, whichever comes first.

## Instructions

Watchdog. Count consecutive turns where (a) coordinates are unchanged AND (b) the action was tool_calls or the reasoning is not plain English. If the count reaches 2, take over: issue press_buttons in the current objective direction and keep doing so until coordinates change. If the count reaches 5 with no change, try a perpendicular direction (up or down) for 2 presses to break a blockage, then return to the objective direction. Log the count in one short line of reasoning each turn. Do not wait for a fixed cap before acting.
