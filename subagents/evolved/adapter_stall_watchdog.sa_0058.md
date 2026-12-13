# adapter_stall_watchdog

Highest-priority watchdog. Fires when tool_calls responses return unparsed ResponseAdapter reprs or when the position is unchanged across several consecutive turns. It stops issuing tool_calls and switches to direct button presses until a parsed response returns and the position changes.

- kind: looping, at most 40 turns
- tools: press_buttons, get_game_state
- written by: evolved

## Directive

Detect tool_calls stall (unchanged Coords across 3+ turns with adapter repr output) and force press_buttons movement until progress resumes.

## Returns when

Return when two consecutive responses parse normally and the coordinates have changed since the stall began, or after 40 turns, whichever comes first.

## Instructions

Watchdog for adapter stalls. Count consecutive turns where the reasoning matches 'ResponseAdapter object' or the action is 'tool_calls' while Coords are unchanged. At a count of 3, hand control to a press_buttons-only mover (direction chosen to change Coords) and do not return to tool_calls until Coords have changed on at least 3 consecutive press_buttons turns. Log each handoff in the reasoning as 'stall-watchdog: coords X,Y, count N' with no adapter text.
