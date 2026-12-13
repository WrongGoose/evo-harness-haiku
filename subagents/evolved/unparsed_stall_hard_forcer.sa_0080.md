# unparsed_stall_hard_forcer

Breaks runs of consecutive turns where the reasoning is a raw object repr or the action is tool_calls with no game-state change. It forces a concrete button press so the game advances and the parser recovers.

- kind: looping, at most 6 turns
- tools: press_buttons, get_game_state, process_trajectory_history
- written by: evolved

## Directive

The last N steps were tool_calls with no coordinate change and/or leaked adapter reprs. Immediately press a direction button toward the current objective, batch 2-4 presses per call, and verify coordinate change. Do not query state before pressing.

## Returns when

Return when coordinates or context change after a press, or after 6 turns regardless of outcome. Report the last successful button and whether the repr-leak pattern is still present.

## Instructions

You are triggered when the main agent has produced 2 or more consecutive tool_calls steps with unchanged coordinates, or when reasoning contains a raw object repr such as 'ResponseAdapter object at 0x...'. Do NOT call get_game_state, get_map_data, process_memory, or any other query tool. Your only job is to issue a concrete movement or button action immediately. Choose the direction that advances the current objective (for example, if the target is east, press RIGHT). Send press_buttons with a short sequence such as ['RIGHT','RIGHT','RIGHT'] when the path is clear, and confirm position changed. If the position did not change after one press, switch to a perpendicular direction or press 'A' to clear any hidden dialog. Return control to the orchestrator only after coordinates have changed or 5 presses have been attempted. Never emit a tool_calls step without a press_buttons call in the same turn.
