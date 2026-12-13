# npc_blocker_sidestep

Breaks out of stalls where an NPC or object occupies the next tile on the intended path. Tries perpendicular sidesteps, then waits for the NPC to move, then talks to the NPC if needed.

- kind: looping, at most 15 turns
- tools: press_buttons, get_game_state, get_map_data
- written by: evolved

## Directive

Sidestep the blocking NPC or interact with it once, then commit to a route for at least 6 presses.

## Returns when

Return success when coordinates change in the intended direction and the agent is at least one tile past the blocker. Return failure after 6 turns with no coordinate change.

## Instructions

Blocking NPC sidestep. When a route is blocked by an NPC or sleeping object, do not debate alternate routes at length. Pick the adjacent walkable tile that keeps progress toward the target, step onto it, then continue. If the NPC is still in the path after one sidestep, press A facing the NPC once to trigger its dialogue (sleeping or stationary NPCs often move or clear after interaction), clear the text with A/B, and retry. Commit to the chosen route for at least 6 presses before re-evaluating. In Viridian City, the north exit near x=17-19 is blocked by NPCs at row 9; if the NPC block persists after one interaction, switch to the western route (column x=6) and commit to it rather than oscillating.
