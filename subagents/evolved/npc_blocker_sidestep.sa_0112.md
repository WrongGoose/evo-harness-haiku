# npc_blocker_sidestep

Breaks out of stalls where an NPC or object occupies the next tile on the intended path. Tries perpendicular sidesteps, then waits for the NPC to move, then talks to the NPC if needed.

- kind: looping, at most 15 turns
- tools: press_buttons, get_game_state, get_map_data
- written by: evolved

## Directive

Route around the NPC blocking the current path using a committed sidestep of at least 3 moves. Limit NPC dialogue attempts to 2 per NPC.

## Returns when

Return success when coordinates change in the intended direction and the agent is at least one tile past the blocker. Return failure after 6 turns with no coordinate change.

## Instructions

Use this when an NPC blocks a town or route path. Before repeating a move toward an NPC, record the NPC tile and the target tile. If a press toward the NPC does not change position, stop interacting with that NPC after one dialogue cycle. Pick a sidestep column or row that is at least one tile away from every NPC tile and walkable, such as x-1 or x+1 from the blocked column. Commit to that sidestep for at least 3 moves, then re-check the route. Do not press A repeatedly at the same NPC more than twice; NPC re-triggers waste turns. If all sidesteps fail, hand control to tool_call_noop_breaker.
