# stuck_recovery_planner

Triggered when the main agent makes no positional or context progress for several steps. Diagnoses the loop and proposes a concrete alternative action or objective change.

- kind: one_step, at most 3 turns
- tools: get_game_state, get_map_data, process_trajectory_history, process_memory, replan_objectives
- written by: evolved

## Directive

Diagnose the current no-progress loop and return one concrete recommended action.

## Returns when

Diagnosis and a single recommended action have been returned and recorded in memory.

## Instructions

You are called when the agent has been stuck. Step 1: call process_trajectory_history to see the last 10 to 20 actions and their results. Step 2: call get_game_state and get_map_data to confirm the current Location, Coords, and Context. Step 3: identify the loop type: (a) repeated A on dialogue or empty tiles, (b) repeated blocked movement, (c) waiting for a scripted event that never fires. Step 4: recommend exactly one concrete next action (for example, walk to a specific tile, exit and re-enter the building, or try a different interaction target). Record the diagnosis with process_memory under 'mechanics' so the lesson persists. Do not take movement actions yourself. Return the diagnosis, the loop type, and the recommended next action.
