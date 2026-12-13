# same_position_stall_breaker

Detects and breaks prolonged no-progress loops where the player coordinates stay identical across many steps in the overworld. It diagnoses the blocker, tries a bounded set of distinct escape actions, and reports the result to the orchestrator.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, process_memory, run_skill, replan_objectives
- written by: evolved

## Directive

The player has been stuck at the same coordinates for many steps. Diagnose the blocker, try distinct escape moves, and return once the position changes or after the bounded attempt sequence fails.

## Returns when

Return success when the player's coordinates change to a new tile and no dialogue or menu is open. Return failure after the bounded attempt sequence with a diagnostic summary (coordinates, attempted directions, visible state, nearby objects).

## Instructions

You are invoked when the player has stayed at the same (x, y) coordinates for many consecutive steps. Work in this order:
1. Call get_game_state. If a dialogue box, text prompt, menu, or battle is visible, handle that first: press A or B to advance text, or B to exit menus. Do not move until the screen is a clean overworld.
2. Record the current coordinates and the direction of the last few attempted moves. Assume the last direction is blocked.
3. Call get_map_data to check the tiles around the player. Identify adjacent walkable tiles that are not in the blocked direction.
4. Try each unblocked direction once, one press at a time. After each press, check whether coordinates changed. If they did, stop and return success with the new position.
5. If all four directions fail, press B, then A once to clear any hidden prompt, then retry the four directions once more.
6. If still stuck after this sequence, return failure with a summary: coordinates, blocked directions, any dialogue seen, and the NPC or object positions near the player. Do not repeat the same input sequence more than twice.
Never press the same direction more than 3 times in a row without a coordinate change. Keep a short log of each attempt and its outcome so you do not repeat failed actions.
