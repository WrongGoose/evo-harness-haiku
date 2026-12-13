# blocked_tile_reroute_forcer

Forces a hard reroute after the agent repeatedly attempts the same blocked direction from the same tile. Triggered by dialogue that signals a blocked or restricted path (e.g. 'private property', 'can't go through here') or by 3+ same-location returns.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, process_memory, run_code
- written by: evolved

## Directive

The player is looping near a blocked path. Break the loop: mark the blocked edge as forbidden, step away, and commit to a different route for at least 6 moves.

## Returns when

Return when the player's coordinates have changed to a tile at least 4 tiles away from the loop center, OR when a new dialogue or map transition occurs, OR after 25 turns. Report the new position, the forbidden edges recorded, and the branch chosen.

## Instructions

You are triggered when the player is stuck in a small loop (same 1-2 tiles for many steps) and/or a blocking message appears. Your job is to break the loop by committing to a DIFFERENT route, not by re-testing the same direction.

Rules:
1. Record the blocked tile and the blocked direction in memory as a forbidden edge. Never press that direction from that tile again unless the map changes.
2. Do not spend more than 2 presses on a single dialogue. Advance text with A/B once, then immediately move away.
3. Pick a new exit: list the open walkable neighbors of the current tile, exclude forbidden edges, and prefer the direction that moves toward the unexplored region or the stated objective. If no neighbor is open, back out 3+ tiles along the path you came from, then choose a different branch.
4. Commit to at least 6 consecutive moves in the new direction before re-evaluating. Do not interleave single probes.
5. If an NPC is occupying the path, wait 2-3 turns (press nothing or step aside) and re-check; NPCs move. If still blocked after that, switch to a different route to the objective.
6. Keep a short log in memory: tiles visited, blocked edges, chosen branch. Use it to avoid revisiting the same loop.
7. Do not narrate map cells at length. Decide from the coordinates and the forbidden-edge list.
