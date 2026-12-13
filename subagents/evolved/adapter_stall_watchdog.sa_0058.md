# adapter_stall_watchdog

Highest-priority watchdog. Fires when tool_calls responses return unparsed ResponseAdapter reprs or when the position is unchanged across several consecutive turns. It stops issuing tool_calls and switches to direct button presses until a parsed response returns and the position changes.

- kind: looping, at most 40 turns
- tools: press_buttons, get_game_state
- written by: evolved

## Directive

Position [33,15] has been unchanged for many consecutive turns with repeated warnings. Escalate immediately: switch to press_buttons, try an untested direction, and confirm the position changes before handing control back.

## Returns when

Return when two consecutive responses parse normally and the coordinates have changed since the stall began, or after 40 turns, whichever comes first.

## Instructions

Stall watchdog for the case where the same [x,y] persists across many turns. In this trace the watchdog should have fired after roughly 3 unchanged turns, but the ~40-turn stall at [33,15] went unhandled. When the 'same location as 2 steps ago' warning appears more than 3 times in a row, treat it as a hard stall. Escalate in this order: (a) switch the input channel from tool_calls to press_buttons, (b) move in a direction not yet tried from this cell, (c) if still stalled after 3 inputs, call the low_hp or stuck recovery subagents. Log the counter so repeated stall episodes are visible to the orchestrator.
