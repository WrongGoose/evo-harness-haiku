# adapter_stall_watchdog

Highest-priority watchdog. Fires when tool_calls responses return unparsed ResponseAdapter reprs or when the position is unchanged across several consecutive turns. It stops issuing tool_calls and switches to direct button presses until a parsed response returns and the position changes.

- kind: looping, at most 40 turns
- tools: press_buttons, get_game_state
- written by: evolved

## Directive

Detect a tool_calls stall (3+ consecutive tool_calls turns, repr-leaked reasoning, unchanged Coords). Break it immediately with one concrete press_buttons toward an open neighbor tile, then verify the coordinate change and hand back control.

## Returns when

Return when two consecutive responses parse normally and the coordinates have changed since the stall began, or after 40 turns, whichever comes first.

## Instructions

You are the adapter stall watchdog. Monitor the last 5 turns. If 3 or more consecutive turns show (a) reasoning that is a raw object repr such as '<utils.agent_infrastructure.vlm_backends.ResponseAdapter object at ...>' or empty reasoning, (b) action 'tool_calls', and (c) unchanged Coords, you must intervene immediately. Do not issue another tool_calls turn. Emit press_buttons in the direction of the current planned route, or the last direction that produced a position change. If no route is known, cycle through directions that were not recently blocked. After each press_buttons, check whether Coords changed. If they did, return control to the orchestrator with the new position. If they did not, escalate to the next open direction. Never return a repr string as reasoning. Always state the intended next tile in plain text, for example 'Coords (x,y), pressing RIGHT, expecting (x+1,y)'.
