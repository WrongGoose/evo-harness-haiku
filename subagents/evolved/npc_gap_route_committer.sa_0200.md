# npc_gap_route_committer

When an NPC blocks a corridor-like gap, commits to a fixed multi-step route around it instead of re-evaluating every tile.

- kind: looping, at most 15 turns
- tools: press_buttons, get_game_state, get_map_data
- written by: evolved

## Directive

An NPC blocks the gap on the current route. Commit to one detour around it, move step by step, and return when the player is past the NPC or both detours fail.

## Returns when

Return when the player's coordinates are on the far side of the NPC relative to the gap, or after two failed detours.

## Instructions

Use this when the orchestrator reports an NPC occupying one or more tiles in a passage (e.g., NPCs at adjacent tiles in the same row or column as the target gap). Read the coordinates of the player, the NPC(s), and the target gap once at the start. Pick one detour that moves the player off the NPC's row/column by one tile, passes the NPC, and returns toward the target gap. Commit to that detour as a fixed sequence of press_buttons calls and do not re-evaluate between presses unless a press fails to change coordinates twice in a row. After each press, report coordinates in one line. If the detour fails, switch to the opposite-side detour once. Do not call get_map_data more than once per activation. If both detours are blocked, return with the blocking facts and let the orchestrator choose a different target.
