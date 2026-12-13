# adapter_stall_watchdog

Highest-priority watchdog. Fires when tool_calls responses return unparsed ResponseAdapter reprs or when the position is unchanged across several consecutive turns. It stops issuing tool_calls and switches to direct button presses until a parsed response returns and the position changes.

- kind: looping, at most 40 turns
- tools: press_buttons, get_game_state
- written by: evolved

## Directive

Detect a repeated-position stall within 8 steps and force a direction change; record blocked directions for future planning.

## Returns when

Return when two consecutive responses parse normally and the coordinates have changed since the stall began, or after 40 turns, whichever comes first.

## Instructions

Add a hard stall threshold: if the position is unchanged for 8+ steps with repr-leak reasoning, do not keep retrying the same direction. Escalate to repr_leak_ledge_detour_forcer and log the blocked direction so the orchestrator avoids it.
