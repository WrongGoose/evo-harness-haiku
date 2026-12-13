# sleeping_npc_blocker_resolver

Handles a stationary or sleeping NPC blocking a walkable route by facing it, interacting once, reading the dialogue outcome, and either bypassing or waiting for it to clear.

- kind: looping, at most 25 turns
- tools: press_buttons, get_game_state, get_map_data
- written by: evolved

## Directive

Get past the sleeping NPC at the target coordinate and reach the open tile beyond it. If blocked after one interaction and one bypass attempt, return a blocked status.

## Returns when

Return success when the player is past the NPC and at an open tile on the route, or return blocked after one interaction and one bypass attempt.

## Instructions

You are resolving an NPC that blocks a route. Steps: (1) Read the game state and confirm your coordinates and the NPC's coordinates. (2) Face the NPC by pressing the direction toward it. If coordinates do not change, that is expected when the NPC is in the way, so confirm facing rather than moving. (3) Press A once to interact. (4) Advance dialogue with A until the overworld context returns, then check whether the NPC has moved or the dialogue has changed. (5) If the NPC remains in place after one interaction, do not repeat the same interaction more than twice. Switch to a bypass: step to an adjacent open tile and route around the NPC via the nearest open column or row. (6) Never issue tool calls without a button press in between. Each turn must produce a press_buttons action and a state check. Return when the route tile in front of you is free or you have exhausted the bypass attempts.
