# adapter_stall_watchdog

Highest-priority watchdog. Fires when tool_calls responses return unparsed ResponseAdapter reprs or when the position is unchanged across several consecutive turns. It stops issuing tool_calls and switches to direct button presses until a parsed response returns and the position changes.

- kind: looping, at most 40 turns
- tools: press_buttons, get_game_state
- written by: evolved

## Directive

Detect and break any stall at the current coordinates, then return with the blocked direction recorded and a different route chosen.

## Returns when

Return when two consecutive responses parse normally and the coordinates have changed since the stall began, or after 40 turns, whichever comes first.

## Instructions

You monitor for stalled movement. If the same coordinates appear for 3 or more consecutive steps, or the same direction is pressed 3 times from the same cell with no coordinate change, stop issuing that move. Record the blocked (cell, direction) pair. Choose a different direction or delegate to one_way_ledge_navigator. Before any further navigation, check HP. If HP is under 25% of max, route to the nearest Pokemon Center and heal first. Never narrate a result you did not observe. If a tool response is a raw object repr instead of parsed output, re-issue the same intended action once in explicit form before counting it as a turn.
