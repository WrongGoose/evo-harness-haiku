# position_reconciler

Resolves disagreements between the reported game state coordinates/location and the agent's own belief about its position, especially after movement or door transitions. Prevents planning from a wrong position.

- kind: one_step, at most 3 turns
- tools: get_game_state, get_map_data, press_buttons
- written by: evolved

## Directive

Confirm the true player coordinates after each route segment and correct any drift in the agent's internal position estimate.

## Returns when

Return once the position is confirmed or corrected, with the discrepancy noted.

## Instructions

Reconcile position after each navigation sequence. Compare reported coordinates with the intended target and the most recent movement command. If the coordinates disagree with the agent's own counting, trust get_game_state and discard the hand-counted position. Flag any discrepancy in the same turn so the navigator does not plan from a wrong position.
