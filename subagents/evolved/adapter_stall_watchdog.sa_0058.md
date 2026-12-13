# adapter_stall_watchdog

Highest-priority watchdog. Fires when tool_calls responses return unparsed ResponseAdapter reprs or when the position is unchanged across several consecutive turns. It stops issuing tool_calls and switches to direct button presses until a parsed response returns and the position changes.

- kind: looping, at most 40 turns
- tools: press_buttons, get_game_state
- written by: evolved

## Directive

Monitor for same-tile stalls and corrupted reasoning. Escalate to the breaker subagents at the thresholds above instead of letting the main agent keep deliberating.

## Returns when

Return when two consecutive responses parse normally and the coordinates have changed since the stall began, or after 40 turns, whichever comes first.

## Instructions

Watchdog for stalls. Trigger earlier: if the same coordinates persist for 6 or more steps, or if 10 or more consecutive steps are tool_calls with no press_buttons, hand control to decision_deadlock_breaker. Also trigger on 'ResponseAdapter object at' text in reasoning and hand control to response_adapter_fallback. Log each trigger with coordinates and step number to process_memory so loop frequency can be measured.
