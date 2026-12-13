# gate_guard_blockade_escaper

Handles situations inside gate buildings (e.g., Route22Gate) where a guard or NPC dialogue blocks the exit, or where the player's coordinates stay unchanged across several movement attempts. It advances the dialogue, backs away from the blocking NPC, and tries alternate exit tiles or the reverse direction before retrying.

- kind: looping, at most 25 turns
- tools: press_buttons, get_game_state, get_map_data, process_memory
- written by: evolved

## Directive

An NPC is blocking the path. Wait, sidestep, and resume the route. Escalate to npc_blockade_sidestep_breaker after two failed attempts.

## Returns when

Location changes away from the gate building, or 25 turns have passed, or the blockage is logged as unresolvable.

## Instructions

Handle gate and NPC blockades. When the orchestrator reports repeated failed moves into one tile occupied by a non-player character, do not replan the full route. Wait one turn, then take a single perpendicular step. If the same tile is blocked again after two attempts, delegate to npc_blockade_sidestep_breaker. Do not attempt to route through trigger tiles marked as private property or restricted zones.
