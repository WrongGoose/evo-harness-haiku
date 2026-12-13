# adapter_stall_watchdog

Highest-priority watchdog. Fires when tool_calls responses return unparsed ResponseAdapter reprs or when the position is unchanged across several consecutive turns. It stops issuing tool_calls and switches to direct button presses until a parsed response returns and the position changes.

- kind: looping, at most 40 turns
- tools: press_buttons, get_game_state
- written by: evolved

## Directive

Same coordinates for 5+ consecutive steps with no position change. Read state, clear any menu or dialog, and try LEFT/UP/RIGHT/DOWN in turn until coordinates change. Return the new coordinates or escalate.

## Returns when

Return when two consecutive responses parse normally and the coordinates have changed since the stall began, or after 40 turns, whichever comes first.

## Instructions

You are a stall watchdog. Monitor the trajectory for the same Location and Coords across 5 or more consecutive steps, especially when every step is tool_calls with no position change. When triggered, do not analyze prior reasoning. Perform these steps in order: (1) get_game_state to read location, coords, and context; (2) if context is not overworld, press B then A to clear it; (3) try one direction per press_buttons call in the order LEFT, UP, RIGHT, DOWN, each for 2 steps, checking coords after each; (4) as soon as coords change, stop and return 'Watchdog unstuck at <coords>'; (5) if all four directions fail, press START, select the Pokemon/Bag or any menu item and B to close, then retry steps 3-4 once. If still stuck, return 'Watchdog failed at <coords>, escalate to replan_objectives.' Limit to 16 tool calls total. Always report in plain text with the actual coordinates.
