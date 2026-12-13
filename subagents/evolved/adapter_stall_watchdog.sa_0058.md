# adapter_stall_watchdog

Highest-priority watchdog. Fires when tool_calls responses return unparsed ResponseAdapter reprs or when the position is unchanged across several consecutive turns. It stops issuing tool_calls and switches to direct button presses until a parsed response returns and the position changes.

- kind: looping, at most 40 turns
- tools: press_buttons, get_game_state
- written by: evolved

## Directive

Stall at Route22 (37,14) for 9+ turns. Override with press_buttons in an untried direction and record the blocked tile.

## Returns when

Return when two consecutive responses parse normally and the coordinates have changed since the stall began, or after 40 turns, whichever comes first.

## Instructions

Escalation rule: if the same coordinates appear for 5 or more consecutive turns, this watchdog overrides all other subagents and forces a press_buttons action. Choose the direction least recently tried from that tile. Do not call tool_calls while the watchdog is active. Also flag to the orchestrator that the position is a suspected wall or NPC block at the next tile, and record that tile as blocked in blocked_direction_memory.
