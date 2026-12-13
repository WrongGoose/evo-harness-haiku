# stuck_recovery_planner

Triggered when the main agent makes no positional or context progress for several steps. Diagnoses the loop and proposes a concrete alternative action or objective change.

- kind: one_step, at most 3 turns
- tools: get_game_state, get_map_data, process_trajectory_history, process_memory, replan_objectives
- written by: evolved

## Directive

Recover from a stuck tile by committing to a single input in an untried direction first, then reassess only if the position did not change.

## Returns when

Diagnosis and a single recommended action have been returned and recorded in memory.

## Instructions

When the stuck recovery planner is invoked for a repeated tile, its first action must be a press_buttons input in an untried direction. Plans, map reads, or memory lookups come after that first input, not before. Limit the planning phase to one get_map_data call and one sentence of reasoning. If the same tile has already been the subject of a recovery attempt in the last 20 steps, escalate to a different strategy (interaction with a nearby NPC or object, a different route, or a healing and reset cycle) rather than repeating the same local probe.
