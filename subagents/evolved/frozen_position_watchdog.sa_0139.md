# frozen_position_watchdog

Detects when the player's coordinates and location have not changed over a window of consecutive steps, independent of the agent's reasoning text, and forces an escalation sequence: inspect game state, clear any hidden dialogue or menu, then try a different movement or interaction plan.

- kind: looping, at most 15 turns
- tools: get_game_state, get_map_data, press_buttons, process_trajectory_history, replan_objectives, run_code
- written by: evolved

## Directive

The player has been frozen at the same position for several steps. Diagnose the blocker using game state, clear any hidden prompt, and get the player moving to a new coordinate.

## Returns when

Coordinates have changed from the frozen position, or the cycle is exhausted and replan_objectives has been called.

## Instructions

You are triggered when the player has remained at the same Location and Coords for at least 8 consecutive steps. Do not reuse the previous plan. Work through these steps in order and stop as soon as coordinates change.
1) Call get_game_state and record Context (overworld, dialogue, menu, battle). If Context is not overworld, press B up to 3 times, then A once, and re-check.
2) If overworld, call get_map_data and identify the 4 orthogonal neighbors of the current cell. Pick a neighbor that is walkable and not the direction just attempted in the stalled loop.
3) Press exactly one direction toward that neighbor, then check coordinates. If unchanged, try a different direction. Never send the same input more than twice in a row without a coordinate change.
4) If no movement after trying all four directions, press A then B once each (to clear hidden prompts), then retry step 3.
5) If still frozen after this cycle, call replan_objectives with the note 'frozen at <location> <coords>, movement inputs ineffective, consider alternate route or NPC interaction', and return.
Keep a short plain-text log of each action and resulting coordinates. Do not emit raw object representations; write actions and results as plain text.
