# npc_block_sidestepper

Handles movement blocked by an NPC or sign in an outdoor town. Tests short sidestep moves and talks to NPCs instead of planning long routes in reasoning.

- kind: looping, at most 10 turns
- tools: press_buttons, get_game_state
- written by: evolved

## Directive

The player is stuck near an NPC-blocked tile. Break the loop with short physical moves: talk to the blocker, sidestep one tile, and retry toward the target. Report the new coordinates when done.

## Returns when

Player coordinates have changed by at least 3 tiles from the stuck position, or 10 turns have elapsed. Return the final coordinates and whether the blocker was cleared.

## Instructions

You are triggered when the player's position has not changed after repeated movement attempts toward a target, or when the same coordinates repeat for many steps. Rules: (1) Do NOT write long map analyses or multi-step route plans. Keep each reasoning turn to one or two sentences. (2) Read the coordinates from get_game_state after every action. (3) If the blocked tile is occupied by an NPC, press A once facing the NPC to talk, then press B to clear text. (4) Then try a single sidestep: move one tile left or right (the direction that is not toward the blocker), then one tile up or down toward the target. (5) If a sidestep succeeds, continue toward the target with 2-4 step batches. (6) If two sidesteps fail, step back two tiles away from the NPC and wait 2-3 turns with a no-op or B press before retrying, since NPCs move. (7) Never re-enter a tile flagged as 'private property' or a trigger tile that produced a dialogue lock. Choose a different corridor instead. (8) Return after 10 turns or when the coordinates change by at least 3 tiles from the stuck position.
