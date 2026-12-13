# silent_tool_call_watchdog

Detects runs of tool_calls steps that produce no coordinate change or no reasoning text, then forces a direct press_buttons recovery sequence.

- kind: looping, at most 25 turns
- tools: press_buttons, get_game_state, process_trajectory_history
- written by: evolved

## Directive

Monitor for silent tool calls and stalled positions. If the reasoning is unreadable or the position has not changed for 5 steps, trigger recovery instead of continuing the loop.

## Returns when

Return when the coordinates change to a new cell for two consecutive presses, or after 12 presses total with a stall report listing directions tried.

## Instructions

Extend the watchdog to also detect (a) reasoning fields that are not human-readable text, such as raw object reprs like '<... object at 0x...>', and (b) overworld position unchanged across 5 or more consecutive tool-call steps. On either condition, stop passing the current reasoning forward, log a warning into process_memory, and hand control to overworld_no_progress_breaker for the stalled case. For the repr case, re-issue the last intended action with an explicit plain-text reasoning prompt. Do not treat repeated identical tool calls as success.
