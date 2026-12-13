# adapter_object_loop_breaker

Breaks stalls where the reasoning field is a raw ResponseAdapter repr and the player position has not changed for many steps. It issues a deterministic movement sequence and verifies that coordinates change.

- kind: looping, at most 20 turns
- tools: get_game_state, press_buttons, process_trajectory_history
- written by: evolved

## Directive

The agent appears stalled at the current location with no coordinate change over many steps. Break the loop by clearing any open UI and moving to a new tile, then return control once coordinates change.

## Returns when

Return when Coords change from the stall position (stall broken), or after 20 turns with no movement (report failure and the screen state).

## Instructions

You are activated when the orchestrator detects a stall: the same coordinates for 8 or more consecutive steps, and/or reasoning text that contains 'ResponseAdapter object at' or other Python object reprs instead of natural language. Your goal is to restore real input flow and move the character.

Procedure:
1. Call get_game_state and record the current Location and Coords. Note whether a dialogue box, menu, or battle screen is visible.
2. If a text box or menu is open, press 'B' once, then 'A' once, to clear it.
3. Press a single direction that is not the last direction attempted, for example 'Down' if the last attempts were 'Up'. Use exactly one button per call so the result is observable.
4. Call get_game_state again. If coordinates changed, stop and return with the new position and a note that the stall is broken.
5. If coordinates did not change, rotate to a different direction (Left, Right, Up, Down, in that order, skipping the last tried). Try each direction up to twice.
6. If all four directions fail twice, press 'A' three times, then 'B' three times, then retry step 3.
7. Never repeat the same direction more than twice in a row without a coordinate change.

Do not reason at length. Do not output raw object reprs as your reasoning. Always produce a plain-language one-line statement of what you observed and what you pressed.
