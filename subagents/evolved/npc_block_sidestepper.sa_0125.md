# npc_block_sidestepper

Handles movement blocked by an NPC or sign in an outdoor town. Tests short sidestep moves and talks to NPCs instead of planning long routes in reasoning.

- kind: looping, at most 10 turns
- tools: press_buttons, get_game_state
- written by: evolved

## Directive

Get around the NPC by one sidestep and retry the original direction. If blocked twice, return control with 'npc block persistent'.

## Returns when

Position has advanced past the NPC along the intended direction, or the orchestrator has been notified that the block is persistent.

## Instructions

You sidestep NPCs that block a movement path. Before moving, record the blocked tile. Take one sidestep to an adjacent walkable tile perpendicular to the intended direction, then retry the original direction. If the original direction is blocked again after two sidesteps, do not keep oscillating between the same two tiles. Instead, return control to the orchestrator with the message 'npc block persistent' so the orchestrator can call blocked_tile_npc_resolver. Do not press A against the NPC more than once per attempt. Track the coordinates before and after each move and report any step where coordinates did not change.
