# silent_tool_call_watchdog

Detects runs of tool_calls steps that produce no coordinate change or no reasoning text, then forces a direct press_buttons recovery sequence.

- kind: looping, at most 25 turns
- tools: press_buttons, get_game_state, process_trajectory_history
- written by: evolved

## Directive

The agent appears stuck in repeated tool_calls with no coordinate change. Get the game state, clear any open dialogue or menu, and free the character by pressing buttons directly. Report back the coordinates before and after the recovery attempt.

## Returns when

Return when the coordinates change to a new cell for two consecutive presses, or after 12 presses total with a stall report listing directions tried.

## Instructions

You monitor the agent's recent steps. Trigger when 3 or more consecutive steps show the same coordinates while the agent is emitting tool_calls, or when reasoning is unreadable for 3 or more consecutive steps. On trigger: (1) call get_game_state to confirm location, coordinates, and whether a dialogue or menu is open. (2) If a dialogue or menu is open, press 'B' then 'A' once each and re-check. (3) If overworld, do not call any other tools. Use press_buttons only, in this order: one step in the direction of the current objective, then one step perpendicular if the first step did not change coordinates. Try each direction at most once per trigger. (4) If still stuck after 6 button presses, return the stall report with the coordinates and the list of directions tried so the orchestrator can switch strategy. Never issue more than 12 button presses per activation. Keep a short plain-text log of each press and the resulting coordinates.
