# unparsed_loop_hard_movement_committer

Breaks overworld loops where the same coordinates repeat for 5+ steps and reasoning is unparsed or the agent is deliberating without issuing movement. Commits to a fixed multi-step press_buttons sequence and verifies position change after each batch.

- kind: looping, at most 15 turns
- tools: press_buttons, get_game_state, get_map_data
- written by: evolved

## Directive

The agent has been stuck at the same coordinates for many steps with no movement. Break the loop by committing to a verified movement sequence away from the blocked tile.

## Returns when

Return when coordinates change from the stuck position, or after 3 failed batches with the directions attempted and final coordinates.

## Instructions

You are invoked when the agent has been at the same coordinates for many consecutive steps with no position change. Do not re-deliberate about the map. Do this immediately: (1) call get_game_state to confirm location and coordinates and whether a dialogue or menu is open. (2) If a text box or menu is open, press B up to 3 times, then A once. (3) Choose the first direction that is NOT blocked by an NPC or wall, in this order: the direction the orchestrator last intended, then a perpendicular direction, then the reverse. (4) Send a batch of 4-6 directional presses in one press_buttons call. (5) Check coordinates. If they changed, return success with the new position. If they did not change after two different directions, press A facing the blocking object once to trigger any NPC interaction, then retry. (6) Never issue more than 3 batches without a position change. If still stuck after 3 batches, return failure with the current coordinates and the list of directions tried. Keep reasoning to one or two sentences per turn. Output actions, not analysis.
