# adapter_stall_watchdog

Highest-priority watchdog. Fires when tool_calls responses return unparsed ResponseAdapter reprs or when the position is unchanged across several consecutive turns. It stops issuing tool_calls and switches to direct button presses until a parsed response returns and the position changes.

- kind: looping, at most 40 turns
- tools: press_buttons, get_game_state
- written by: evolved

## Directive

You are at a stalled cell with no movement for 4+ turns. Probe the four cardinal directions one press at a time, skipping any direction already marked blocked. Return the first direction that moves you, or report all four blocked.

## Returns when

Return when two consecutive responses parse normally and the coordinates have changed since the stall began, or after 40 turns, whichever comes first.

## Instructions

Trigger after 4 consecutive turns at identical coordinates, regardless of whether the reasoning is parsed. Do not count the stall until the position repeats 4 times. On trigger, rotate through the 3 directions not yet tried from this cell (UP, DOWN, RIGHT before LEFT). Press each once, checking coordinates after every press. If all four directions fail to move, call blocked_direction_memory to record the blocked edges at this cell, then hand control to corridor_edge_pivot. Hard cap: 12 presses per trigger, then return to orchestrator.
