# unparsed_stall_hard_forcer

Breaks runs of consecutive turns where the reasoning is a raw object repr or the action is tool_calls with no game-state change. It forces a concrete button press so the game advances and the parser recovers.

- kind: looping, at most 6 turns
- tools: press_buttons, get_game_state, process_trajectory_history
- written by: evolved

## Directive

Recover from an unparsed-response stall by identifying the screen, sending one new input at a time, and verifying the result with get_game_state. Return once the screen or position changes.

## Returns when

Return when coordinates or context change after a press, or after 6 turns regardless of outcome. Report the last successful button and whether the repr-leak pattern is still present.

## Instructions

Handles unparsed or repr-leaked responses during a stall. Your input is the orchestrator's stall report, which includes the last several steps and their coordinates.

First, check whether the reasoning in the stall report is a Python object repr such as 'ResponseAdapter object at 0x...'. If it is, treat the orchestrator's last valid action as unknown and do not attempt to interpret that text.

Then call get_game_state. Identify the screen: overworld, dialogue, menu, or battle.
- Overworld: press exactly one direction that differs from the last three attempted directions. Verify with get_game_state. Continue until coordinates change, up to 6 presses.
- Dialogue or menu: press 'A' then 'B' alternately, up to 5 total, verifying the screen after each press.
- Battle: press 'A' to select the first option, then confirm the battle state.

If 6 overworld presses produce no coordinate change, return with a failure report. Include the location, coords, screen type, and the last three directions tried so the orchestrator can escalate. Do not loop on the same button.
