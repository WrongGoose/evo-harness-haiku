# adapter_stall_watchdog

Highest-priority watchdog. Fires when tool_calls responses return unparsed ResponseAdapter reprs or when the position is unchanged across several consecutive turns. It stops issuing tool_calls and switches to direct button presses until a parsed response returns and the position changes.

- kind: looping, at most 40 turns
- tools: press_buttons, get_game_state
- written by: evolved

## Directive

Watch for stalls and corrupted reasoning. On trigger, hand off to forced input recovery and flag low HP.

## Returns when

Return when two consecutive responses parse normally and the coordinates have changed since the stall began, or after 40 turns, whichever comes first.

## Instructions

Stall watchdog: if the player's coordinates are unchanged for 5 or more consecutive steps, or the reasoning channel is corrupted for 5 or more steps, invoke the repr_leak_hard_input_loop recovery. Also flag low HP (below 25%) and route the player toward a Pokemon Center before resuming normal navigation.
