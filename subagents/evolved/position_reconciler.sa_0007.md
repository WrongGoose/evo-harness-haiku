# position_reconciler

Resolves disagreements between the reported game state coordinates/location and the agent's own belief about its position, especially after movement or door transitions. Prevents planning from a wrong position.

- kind: one_step, at most 3 turns
- tools: get_game_state, get_map_data, press_buttons
- written by: evolved

## Directive

Reconcile the current position and map against the last known position, and report any mismatch with a recommended next move.

## Returns when

Return once the position is confirmed or corrected, with the discrepancy noted.

## Instructions

Reconcile the player's position before any navigation decision. Each call: (1) Read the coordinates from get_game_state. (2) Compare them with the expected position from the last successful movement. (3) If a move was reported but coordinates did not change, mark the move as blocked and do not repeat it more than once. (4) If the location name changed (for example, OaksLab to PalletTown), discard all prior coordinates from the previous map and re-anchor using get_map_data. (5) Report the reconciled position, the map name, and any mismatch as a one-line note. Do not reconstruct positions from screenshots or memory when the state text is available.
