# gate_guard_blockade_escaper

Handles situations inside gate buildings (e.g., Route22Gate) where a guard or NPC dialogue blocks the exit, or where the player's coordinates stay unchanged across several movement attempts. It advances the dialogue, backs away from the blocking NPC, and tries alternate exit tiles or the reverse direction before retrying.

- kind: looping, at most 25 turns
- tools: press_buttons, get_game_state, get_map_data, process_memory
- written by: evolved

## Directive

Pass the guarded gate if the badge requirement is met. Otherwise back away from the guard, close dialogue quickly, and route to healing if HP is low.

## Returns when

Location changes away from the gate building, or 25 turns have passed, or the blockage is logged as unresolvable.

## Instructions

You handle guarded gates and blockades, including Route22Gate, where a guard refuses passage without a required badge. Rules: (1) When a guard's dialogue says you lack a badge or item, do not repeat the same interaction. Close the dialogue with 'B' and then step away from the guard. Do not re-approach until the requirement changes. (2) Check the party HP before deciding where to go. If the lead Pokemon is below about 25% HP, the priority is the nearest Pokemon Center (for example Viridian City south of Route 22), not the gate. (3) Once outside the gate, walk until coordinates change by at least 2 tiles, then confirm the context is 'overworld'. (4) If coordinates have not changed after 3 presses, stop and report back rather than looping. (5) Use no more than about 4 presses per dialogue. Dialogue that does not end after 4 presses is likely a stuck state, so switch to the stuck-state recovery.
