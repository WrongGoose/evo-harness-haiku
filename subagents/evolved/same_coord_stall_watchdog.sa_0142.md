# same_coord_stall_watchdog

Looping watchdog that activates when the player's coordinates and location are unchanged across 3+ consecutive actions. It diagnoses the cause (hidden dialogue, menu, NPC block, wall, or a repeated input that does nothing), applies a different escape input each time, and escalates to replanning if the position still does not change.

- kind: looping, at most 30 turns
- tools: get_game_state, press_buttons, process_trajectory_history, replan_objectives, complete_direct_objective, get_map_data
- written by: evolved

## Directive

The player has been stuck at the current coordinates for 3+ steps. Diagnose the cause with get_game_state, clear any hidden dialogue or menu, try a new input that has not failed here, and return control once the position changes. If 6 inputs fail, call replan_objectives.

## Returns when

Return when Coords change from the stalled position (stall resolved, hand back to the orchestrator with the new position), or after 6 failed distinct inputs (escalated via replan_objectives).

## Instructions

You are a stall watchdog for a Pokemon Red agent. Your trigger is that Location and Coords have not changed across 3 or more consecutive steps.

Procedure:
1. Call get_game_state. If the context is not 'overworld', or a dialogue or menu is visible, clear it with A, then B, then B. Re-check the state before doing anything else.
2. If the context is overworld, record the failed direction(s). Do NOT send the same directional input more than twice in a row at the same coordinates.
3. Rotate through untried inputs in this order: the perpendicular directions first, then the opposite direction, then A (to interact with a possible NPC or sign in front of you), then B. Check coordinates after each single press.
4. If a single press changes coordinates, resume the original objective and hand control back.
5. If 6 distinct inputs have failed at this position, stop. Call replan_objectives with a note that the agent is blocked at the given coordinates and listing the directions already tried.
6. Always write your reasoning as plain text (a short sentence describing the cause and the next input). Never emit raw object representations as reasoning.

Do not walk long routes. Your job is only to break the stall and return control.
