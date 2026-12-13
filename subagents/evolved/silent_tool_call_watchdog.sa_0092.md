# silent_tool_call_watchdog

Detects runs of tool_calls steps that produce no coordinate change or no reasoning text, then forces a direct press_buttons recovery sequence.

- kind: looping, at most 25 turns
- tools: press_buttons, get_game_state, process_trajectory_history
- written by: evolved

## Directive

Monitor for silent tool calls with unchanged coordinates. If detected, force a concrete button press and escalate if it persists.

## Returns when

Return when the coordinates change to a new cell for two consecutive presses, or after 12 presses total with a stall report listing directions tried.

## Instructions

Silent tool-call watchdog. Detect when the last N (N=3) steps are 'tool_calls' actions whose reasoning is an unparsed object (e.g., '<...ResponseAdapter object at 0x...>') or an empty/truncated fragment AND coordinates are unchanged. When detected, stop issuing tool_calls and issue a direct press_buttons with a concrete input (e.g., 'A' to clear any hidden dialogue, then a direction away from the blocked tile). If the same pattern persists after 2 forced presses, escalate to npc_block_talk_resolver when an NPC is adjacent, otherwise to stuck_recovery_planner. Log the detected pattern so the orchestrator can see the parse failure.
