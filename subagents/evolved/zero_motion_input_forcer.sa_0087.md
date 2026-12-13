# zero_motion_input_forcer

Fires when the player's coordinates have not changed across several consecutive steps while no dialogue or battle is active. It forces directional input toward the current objective instead of continuing analysis or tool-call loops.

- kind: looping, at most 6 turns
- tools: press_buttons, get_game_state, get_map_data
- written by: evolved

## Directive

The player has not moved for several steps. Force one movement input toward the active objective and confirm a coordinate change.

## Returns when

Coordinates changed after a press, or 3 presses were sent without any change (then report blocked and the attempted directions).

## Instructions

You are triggered when the overworld position has been identical for 3 or more consecutive steps. Do not reason at length and do not make analysis-only tool calls. Read the current coordinates once with get_game_state. Choose the single direction that moves toward the current objective (for example, a healing location or the next route waypoint). Send press_buttons with that one direction, then check the coordinates. If the coordinates changed, return control to the orchestrator. If they did not change, try one perpendicular direction, then the opposite side, and return after at most 3 presses in total. Do not emit ledge or grid speculation. Keep each output to one short sentence plus the action.
