# stuck_recovery_planner

Triggered when the main agent makes no positional or context progress for several steps. Diagnoses the loop and proposes a concrete alternative action or objective change.

- kind: one_step, at most 3 turns
- tools: get_game_state, get_map_data, process_trajectory_history, process_memory, replan_objectives
- written by: evolved

## Directive

Produce a recovery plan from the current stuck tile. Exclude every direction and action that already failed, and return the first untried option with its expected result.

## Returns when

Diagnosis and a single recommended action have been returned and recorded in memory.

## Instructions

Stuck recovery planner. Called when the loop breaker fires. First list every direction and action already tried from the current tile, with the result for each. Then pick an option not yet tried: interact with an adjacent object or NPC, exit to the previous map and re-enter, or route to a different known waypoint. Do not re-run the same navigation skill that stalled. Return a concrete next action plan with expected coordinates. Never call a skill that has not been confirmed to exist.
