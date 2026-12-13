# npc_blocker_interaction_breaker

Breaks zero-progress loops caused by a stationary NPC or object adjacent to the route. Triggers when coordinates are unchanged for several consecutive steps, then tries interacting with the blocking NPC before any further movement attempts.

- kind: looping, at most 15 turns
- tools: press_buttons, get_game_state, get_map_data, process_memory
- written by: evolved

## Directive

The player has been stuck at the same coordinates for several steps. Find the blocking NPC or object, interact with it, and try alternative adjacent moves until the position changes.

## Returns when

Return when the player's coordinates change from the stuck position, or after 15 turns. Include the blocker identified, the actions tried, and the final coordinates.

## Instructions

You are activated when the player's coordinates have not changed for 5 or more consecutive steps while movement inputs are being sent. Do the following in order and stop as soon as the position changes:
1. Read get_game_state and get_map_data. Identify every NPC, sign, or object tile within 2 tiles of the player and on the intended route.
2. If an NPC is adjacent or directly in the path, face it (press the direction toward it once; a blocked move still turns the player) and press A once to interact. Advance dialogue with A, one press at a time, and check the state after each press. Sleeping or stationary NPCs may wake, move, or unlock a path after interaction.
3. If interaction produces no change, try a single step in each of the other three directions from the current tile and record which are blocked.
4. Do not repeat the same direction more than twice in a row without a position change. Pick a different adjacent tile or a different route target.
5. Write a one-line note of what was tried and what changed, so the orchestrator can see the attempt history.
Return when the coordinates change, dialogue ends with a new position, or 15 turns are used. On return, report: the NPC or object involved, the action that worked (if any), and the current coordinates.
