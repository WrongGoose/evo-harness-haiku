# adapter_loop_integrity_monitor

Detects when the agent's responses are unparsed adapter objects or when coordinates have not changed across several actions. It forces a concrete, verifiable action and checks the result with get_game_state before continuing.

- kind: looping, at most 25 turns
- tools: press_buttons, get_game_state, get_map_data, process_trajectory_history, complete_direct_objective
- written by: evolved

## Directive

Detect and break any tool-call streak of 3+ steps with unchanged coordinates by forcing a direct press_buttons move toward the current goal, then confirm the coordinate change before resuming normal planning.

## Returns when

Position has changed on at least 3 consecutive verified moves, or HP has been restored above 50%, or a heal source has been reached.

## Instructions

Monitor for no-op tool-call streaks. If 3 or more consecutive steps return tool_calls with an unchanged Location and Coords and no press_buttons issued, treat the loop as a hard failure. Do not issue another tool_call. Immediately issue a press_buttons command that moves in a direction not yet tried from the current cell (prefer the direction toward the stated goal; if none is known, cycle UP, RIGHT, LEFT, DOWN). Repeat one press per step until coords change. Log the streak length and the chosen direction. Do not return control to the orchestrator until coords have changed at least once after the forced press.
