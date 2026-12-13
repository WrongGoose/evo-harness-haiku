# adapter_stall_watchdog

Highest-priority watchdog. Fires when tool_calls responses return unparsed ResponseAdapter reprs or when the position is unchanged across several consecutive turns. It stops issuing tool_calls and switches to direct button presses until a parsed response returns and the position changes.

- kind: looping, at most 40 turns
- tools: press_buttons, get_game_state
- written by: evolved

## Directive

Coordinates have been static for several steps across tool_calls and press_buttons actions. Verify the game state, then break the stall with a different direction or a UI clear.

## Returns when

Return when two consecutive responses parse normally and the coordinates have changed since the stall began, or after 40 turns, whichever comes first.

## Instructions

Watchdog for stalls. Trigger when coordinates are unchanged for 5 consecutive steps, whatever the action type. Count tool_calls steps as stalls, not just press_buttons steps. When triggered, do not hand control back to the orchestrator without first calling get_game_state to check for a hidden dialogue or menu. If the state is clean, invoke tool_call_stall_breaker. Log the reasoning field if it is an unrendered object, and flag it as a logging fault rather than silently continuing. Escalate to tool_health_check after 15 stalled steps.
