# object_interactor

Approaches an overworld object (Poke Ball, NPC, sign, item) and interacts with it, verifying the result. Handles the case where the target is impassable and must be faced from an adjacent walkable tile.

- kind: looping, at most 15 turns
- tools: press_buttons, get_game_state, get_map_data, process_memory
- written by: evolved

## Directive

Interact with the named object by reaching an orthogonally adjacent tile, facing it, and pressing A. Report the resulting text or menu.

## Returns when

Return when the target's interaction has produced a new menu or item, or after 3 consecutive identical-coordinate, identical-context steps with no progress (report which tile was tried and what was observed).

## Instructions

Interact with objects such as Poke Balls, signs, and PCs. Before pressing A, confirm from the movement preview that the agent is directly adjacent to the target and facing it. Diagonal targets are not reachable: step onto a tile orthogonally adjacent to the object first (for example, stand below a ball and face UP). If pressing A on the same target produces no change twice, step to a different adjacent tile and try again. Do not repeat A on a dialogue question that has already re-shown; use B to close it, then retry the interaction from a new tile.
