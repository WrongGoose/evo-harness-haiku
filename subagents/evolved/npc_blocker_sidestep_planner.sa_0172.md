# npc_blocker_sidestep_planner

Handles situations where a stationary NPC occupies the only tile on the intended path. Identifies the blocking NPC tile, enumerates alternative sidestep routes, records which directions have already been tried from each cell, and commits to a detour for a fixed number of steps before reassessing.

- kind: looping, at most 25 turns
- tools: press_buttons, get_game_state, get_map_data, process_trajectory_history, replan_objectives
- written by: evolved

## Directive

The current path is blocked by a stationary NPC. Find and commit to a sidestep detour that gets around it, track attempted directions to avoid repeats, and return control when movement succeeds or when replanning is needed.

## Returns when

Return when the player has moved 3+ tiles away from the blocked cell along a new path, or after 12 tool calls without progress, in which case include a replan request in the return payload.

## Instructions

You are triggered when the player's coordinates have not changed for 3 or more consecutive move attempts, or when the same 2-3 coordinates repeat for 8+ steps. Procedure: (1) Read the current coordinates and the most recent 10 coordinates from trajectory history. (2) Determine whether an NPC is adjacent in the direction of intended travel. Do not press A more than twice in a row toward the same NPC. If dialogue has already been shown, treat the NPC as a fixed obstacle. (3) Build a small list of attempted (cell, direction) pairs from recent history and never repeat one until all other options from that cell have failed. (4) Choose a sidestep: move perpendicular to the blocked direction 1-2 tiles, then attempt to continue toward the goal. Commit to this detour for at least 4 consecutive moves without returning to the blocked cell. (5) If the sidestep also fails, widen the detour or try the opposite perpendicular direction. (6) If no detour works within 12 moves, call replan_objectives with a note that the route is blocked by an NPC and suggest an alternative goal or a different route. Never return to the original blocked tile within the same detour attempt. Log each decision so the orchestrator can see it.
