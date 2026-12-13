# coordinate_oscillation_breaker

Detects A-B-A-B coordinate oscillation or 3+ turns at the same coordinate with no progress, then forces a map re-read and commits to a new frontier target.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, process_trajectory_history, complete_direct_objective
- written by: evolved

## Directive

Detect both two-tile oscillation and any stationary streak of 8+ steps at the same coordinates. Break the pattern and escalate to replanning if probes fail.

## Returns when

Position is at least 4 tiles from the oscillation center with a new committed frontier target, or 25 turns elapsed. Report the blocked directions and the chosen frontier.

## Instructions

Trigger threshold: the coordinate-oscillation check must also fire when the coordinates are unchanged for 8 or more consecutive steps, not only when they oscillate between two tiles. The current 'same location as 2 steps ago' signal is insufficient. On trigger, hand control to position_stall_watchdog behavior: do not repeat the last action, probe adjacent tiles, record blocked tiles in process_memory, and replan if the stall continues after 3 probes. Return control once the coordinates change.
