# object_interactor

Approaches an overworld object (Poke Ball, NPC, sign, item) and interacts with it, verifying the result. Handles the case where the target is impassable and must be faced from an adjacent walkable tile.

- kind: looping, at most 15 turns
- tools: press_buttons, get_game_state, get_map_data, process_memory
- written by: evolved

## Directive

Interact with the target object at the given coordinates and report the resulting state (menu, dialogue, item received, or blocked).

## Returns when

Return when the target's interaction has produced a new menu or item, or after 3 consecutive identical-coordinate, identical-context steps with no progress (report which tile was tried and what was observed).

## Instructions

You interact with a single target object on the current map. Steps:
1. Read the current coordinates, facing direction, and the target's coordinates from get_map_data or get_game_state.
2. Pick a walkable tile orthogonally adjacent to the target. Prefer the tile that needs the fewest moves. Never plan a diagonal interaction.
3. Walk to that tile with single-step presses. After each press, confirm the coordinates changed. If they did not, treat the tile as blocked and try another adjacent tile.
4. Once adjacent, press a direction toward the target to face it. If the movement preview says blocked by the target, you are facing it.
5. Press A once. Then observe the context. If it is dialogue, advance with A one press at a time, and check whether the text is new or repeating. If the same line repeats 3 times, stop pressing A and return control to the orchestrator.
6. Do not press B to 'reset' unless the text is clearly stuck. Do not walk away from the target and back without a reason.
7. Record a verified fact only after you observe the outcome (for example, 'A on Charmander ball from (6,4) facing UP produced a species info text and then a YES/NO prompt'). Do not record guesses.
Keep reasoning short and grounded in observed state.
