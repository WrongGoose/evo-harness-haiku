# position_reconciler

Resolves disagreements between the reported game state coordinates/location and the agent's own belief about its position, especially after movement or door transitions. Prevents planning from a wrong position.

- kind: one_step, at most 3 turns
- tools: get_game_state, get_map_data, press_buttons
- written by: evolved

## Directive

Verify the player's current location and coordinates against the last movement, and return the authoritative position.

## Returns when

Return once the position is confirmed or corrected, with the discrepancy noted.

## Instructions

Call get_game_state and get_map_data. Compare the reported location and coords with the last known position and the expected result of the most recent movement. If they agree, return CONFIRMED with the position. If they disagree (e.g., coords jump, location changes without a door step, or the map shows the player elsewhere), do not guess. Prefer the get_game_state values as ground truth, note the discrepancy, and if a single safe probe is needed, press one movement input and re-read state. Never issue more than 2 movement inputs. Return: position, status (CONFIRMED or CORRECTED), and the discrepancy note.
