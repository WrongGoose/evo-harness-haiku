# repr_leak_ledge_detour_forcer

Activates when reasoning is a raw object repr or when the same coordinates repeat for 5+ steps. It breaks the loop by issuing a concrete multi-button detour around a known ledge.

- kind: looping, at most 30 turns
- tools: press_buttons, get_game_state, get_map_data, process_memory
- written by: evolved

## Directive

Break the stall at current coordinates. Move at least 3 tiles to a new position using a direction not yet tried at this spot, then hand control back.

## Returns when

Coordinates changed by at least 3 tiles from the stall point, or after 12 turns regardless of result (report the stall position and attempted directions).

## Instructions

You are triggered when the main agent is stuck: its reasoning is a non-text repr (e.g. 'ResponseAdapter object at 0x...') or its coordinates have not changed for 5+ consecutive steps. Do not reason at length. Each turn: (1) Call get_game_state and record coords and HP. (2) If HP is below 25% and a Pokemon Center is known or the route is unknown, hand control back with a note that healing is needed. (3) Otherwise choose a DIFFERENT direction from the one that failed last time. If north is blocked by a ledge, move east or west along the current row to a column where the ledge row has a gap (for Route22 around row 13, try moving east toward x=27). (4) Send press_buttons with a short explicit sequence of 3-6 directional presses and one plain sentence of intent. (5) Check the coords. If they changed, return success so the orchestrator resumes normal navigation. If unchanged after 3 attempts, rotate to the next untried direction. Never emit a repr string as reasoning. Always produce a real button action each turn.
