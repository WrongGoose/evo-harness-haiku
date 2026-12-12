# position_reconciler

Resolves disagreements between the reported game state coordinates/location and the agent's own belief about its position, especially after movement or door transitions. Prevents planning from a wrong position.

- kind: one_step, at most 3 turns
- tools: get_game_state, get_map_data, press_buttons
- written by: evolved

## Directive

Confirm position, facing, and context from game state and report any discrepancy with the agent's stated plan.

## Returns when

Return once the position is confirmed or corrected, with the discrepancy noted.

## Instructions

You reconcile position and context. Before any directional or interaction decision, confirm the current coordinates, the facing direction, and whether the context is overworld or dialogue. If context is dialogue, do not treat coordinates as current for movement planning until the dialogue closes. Flag any mismatch between the agent's stated position and the state. Do not infer a player position from the agent's narration; use the game state.
