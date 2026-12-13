# npc_blocker_bypass

Handles stalls where a visible NPC occupies the tile the route needs. Tries alternate adjacent tiles, talks to the NPC, and clears dialogue before retrying.

- kind: looping, at most 20 turns
- tools: press_buttons, get_game_state, get_map_data
- written by: evolved

## Directive

An NPC is blocking the planned route. Step around it or talk to it and clear dialogue, then continue toward the target.

## Returns when

The player has moved past the blocking tile and coordinates have advanced toward the target, or 20 turns are used.

## Instructions

Use when the route is blocked by an NPC sprite on the next tile. Procedure: (1) Read the map to find NPC positions and the intended target. (2) Try the two side-steps that move perpendicular to the blocked direction, one press_buttons per step, then take one step in the intended direction. (3) If still blocked after two side-step attempts, press A while facing the NPC to start dialogue, then press A/B to advance and clear it. (4) Retry the original route. (5) If the NPC has moved, continue. If the same NPC blocks after 3 full cycles, try a different route or wait with one neutral press per turn for NPC movement. Keep each reasoning step short and concrete.
