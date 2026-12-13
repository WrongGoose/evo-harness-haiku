# blocked_route_reroute_forcer

Detects when a movement or talk attempt is blocked by an NPC, a sign, or a 'private property' / 'can't go through here' dialogue, marks that tile-and-direction as impassable in the local map, and forces a reroute via an alternate path or a different exit.

- kind: looping, at most 25 turns
- tools: press_buttons, get_game_state, get_map_data, process_memory, run_code, replan_objectives
- written by: evolved

## Directive

The current move from the same cell was blocked by an NPC or a restricted-area message. Mark the blocked direction, clear the dialogue, and reroute along an unblocked path toward the current objective.

## Returns when

Coordinates have changed to a new cell and the agent is committed to a route that avoids all BLOCKED entries, or replan_objectives has been called because no unblocked route exists.

## Instructions

You are triggered when the agent has been in the same overworld cell for 3 or more steps, or when dialogue containing 'can't go through', 'private property', 'do not enter', or similar appears after a move attempt. Do the following: (1) Record the blocked cell and direction in process_memory as BLOCKED(x,y,dir, reason). (2) Do NOT press A to talk to the same NPC again unless the objective explicitly requires talking to it. (3) Clear any dialogue with B or A, then confirm coordinates are unchanged. (4) Use get_map_data to list alternative walkable neighbors and candidate routes that avoid every BLOCKED entry. (5) Choose the route that makes net progress toward the current objective's target coordinate, and commit to it for at least 5 steps before re-evaluating. (6) If no unblocked route exists within reach, call replan_objectives with the blocked-route fact so the orchestrator can select another destination or a different gate. Never issue the same directional press more than twice from the same cell without a coordinate change.
