# gate_guard_blockade_escaper

Handles situations inside gate buildings (e.g., Route22Gate) where a guard or NPC dialogue blocks the exit, or where the player's coordinates stay unchanged across several movement attempts. It advances the dialogue, backs away from the blocking NPC, and tries alternate exit tiles or the reverse direction before retrying.

- kind: looping, at most 25 turns
- tools: press_buttons, get_game_state, get_map_data, process_memory
- written by: evolved

## Directive

The player has been stationary or oscillating near an NPC blockade. Break the loop by choosing an untried adjacent tile or a different movement axis. Return BLOCKED with tried tiles if no escape exists within 8 steps.

## Returns when

Location changes away from the gate building, or 25 turns have passed, or the blockage is logged as unresolvable.

## Instructions

You handle NPC or gate blockades that stop forward movement. Trigger when the player's coordinates are unchanged for 3 or more consecutive steps, or when the same coordinate repeats in the loop warning. On trigger: (1) Stop re-issuing the same route decision. (2) List the adjacent walkable tiles and mark which were already tried in the recent history. (3) Pick the untried option that moves the player farthest from the blocking NPC, or that changes the axis of movement (horizontal to vertical or the reverse). (4) Make at most one press_buttons call per step, and check the coordinates after each step. (5) If no untried neighbor exists, or if 8 steps pass without a coordinate change, return control to the orchestrator with status BLOCKED and the list of tried tiles. Do not wait for NPCs to move unless you have seen them move. Do not enter a gate or building marked as private or restricted unless no other route exists.
