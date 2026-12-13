# blocked_tile_memory_router

Records any tile where a move produced a blocking dialogue (e.g., 'can't go through', 'private property', sign text) as impassable, then forces a route around it using a different direction or a different path.

- kind: looping, at most 15 turns
- tools: press_buttons, get_game_state, get_map_data, process_memory, replan_objectives
- written by: evolved

## Directive

Advance the blocking dialogue, mark the blocked tile-direction as impassable in memory, and take a committed alternate move away from it.

## Returns when

Coordinates change to a new tile not previously marked blocked, or after 15 turns / two consecutive blocks with no new tile reached (then escalate to replan_objectives).

## Instructions

You are triggered when a movement press results in a blocking or private-property dialogue, or when coordinates are unchanged after a move. Steps: (1) Advance the dialogue once with press_buttons. (2) Write the blocked tile and direction to process_memory as a permanent wall, e.g. 'BLOCKED: (x,y) dir=N reason=private property'. (3) Do NOT retry that tile-direction pair. (4) Pick the next candidate from a different direction or a waypoint that avoids the blocked tile, and commit to it for at least 4 consecutive moves. (5) If two different blocked tiles are hit in a row, call replan_objectives instead of re-analyzing the map. Keep reasoning to a few sentences per step. Never describe the same map again without issuing a movement press in the same step.
