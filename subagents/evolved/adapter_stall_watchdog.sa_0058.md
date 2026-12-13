# adapter_stall_watchdog

Highest-priority watchdog. Fires when tool_calls responses return unparsed ResponseAdapter reprs or when the position is unchanged across several consecutive turns. It stops issuing tool_calls and switches to direct button presses until a parsed response returns and the position changes.

- kind: looping, at most 40 turns
- tools: press_buttons, get_game_state
- written by: evolved

## Directive

Detect stalls early (5 unchanged steps or 3 repr steps) and hand off to the committed walker instead of allowing long tool_calls-only sequences.

## Returns when

Return when two consecutive responses parse normally and the coordinates have changed since the stall began, or after 40 turns, whichever comes first.

## Instructions

Stall watchdog threshold: if coordinates are unchanged for 5 consecutive steps, or any repr leak appears in 3 consecutive steps, hand control to repr_leak_committed_walker. Report the stall start step, coordinates, and the number of tool_calls steps without movement. Do not wait for the 20-step pattern seen in steps 6652-6674.
