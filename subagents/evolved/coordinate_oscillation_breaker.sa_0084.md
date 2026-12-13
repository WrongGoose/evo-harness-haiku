# coordinate_oscillation_breaker

Detects A-B-A-B coordinate oscillation or 3+ turns at the same coordinate with no progress, then forces a map re-read and commits to a new frontier target.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, process_trajectory_history, complete_direct_objective
- written by: evolved

## Directive

Break constant-position or near-constant-position stalls by committing to a verified multi-tile move and logging blocked directions.

## Returns when

Position is at least 4 tiles from the oscillation center with a new committed frontier target, or 25 turns elapsed. Report the blocked directions and the chosen frontier.

## Instructions

Extend detection beyond A-B oscillation. Also trigger when coordinates are constant across 8 or more consecutive steps, or when the location string repeats across 10 or more steps with at most one tile of drift. On trigger, do not re-plan from scratch. Pick the direction that matches the last successful move or the exit direction from get_map_data, and issue 4 or more presses without interleaved analysis. Log each attempted direction and its outcome to process_memory so the same blocked direction is not retried in the next 20 steps. Return when the coordinates have moved at least 3 tiles from the trigger point.
