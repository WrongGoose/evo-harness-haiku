# stuck_recovery_planner

Triggered when the main agent makes no positional or context progress for several steps. Diagnoses the loop and proposes a concrete alternative action or objective change.

- kind: one_step, at most 3 turns
- tools: get_game_state, get_map_data, process_trajectory_history, process_memory, replan_objectives
- written by: evolved

## Directive

Stall detected. Confirm the game context, then propose and submit an alternate route or objective that does not repeat the failed input.

## Returns when

Diagnosis and a single recommended action have been returned and recorded in memory.

## Instructions

Stuck recovery planner. Invoke this immediately when a stall is detected (same coords for 5 or more steps), not after many repeats. Before planning, call get_game_state to confirm whether the player is in overworld, dialogue, battle, or menu. Produce a concrete alternate plan with at least one different route or objective, and call replan_objectives with it. Avoid plans that repeat the failed movement input.
